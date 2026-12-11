package com.example.viewmodel

import android.app.Application
import android.content.Context
import android.net.Uri
import android.util.Log
import androidx.lifecycle.AndroidViewModel
import androidx.lifecycle.ViewModel
import androidx.lifecycle.ViewModelProvider
import androidx.lifecycle.viewModelScope
import com.example.data.AppDatabase
import com.example.data.DocxParser
import com.example.data.HymnEntity
import com.example.data.HymnRepository
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.ExperimentalCoroutinesApi
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.SharingStarted
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.asStateFlow
import kotlinx.coroutines.flow.combine
import kotlinx.coroutines.flow.flatMapLatest
import kotlinx.coroutines.flow.flowOf
import kotlinx.coroutines.flow.stateIn
import kotlinx.coroutines.launch
import kotlinx.coroutines.withContext

import kotlinx.coroutines.flow.first

class HymnViewModel(application: Application) : AndroidViewModel(application) {
    private val repository: HymnRepository
    private val _searchQuery = MutableStateFlow("")
    val searchQuery = _searchQuery.asStateFlow()

    private val _selectedHymn = MutableStateFlow<HymnEntity?>(null)
    val selectedHymn = _selectedHymn.asStateFlow()

    private val _isLoading = MutableStateFlow(false)
    val isLoading = _isLoading.asStateFlow()

    private val _importStatus = MutableStateFlow<String?>(null)
    val importStatus = _importStatus.asStateFlow()

    // Settings states with persistence via SharedPreferences
    private val sharedPrefs = application.getSharedPreferences("hymnal_settings", Context.MODE_PRIVATE)

    private val _fontSize = MutableStateFlow(sharedPrefs.getFloat("font_size", 18f))
    val fontSize = _fontSize.asStateFlow()

    private val _themeMode = MutableStateFlow(sharedPrefs.getString("theme_mode", "red_gold_blue") ?: "red_gold_blue")
    val themeMode = _themeMode.asStateFlow()

    private val _fontFamilyType = MutableStateFlow(sharedPrefs.getString("font_family", "Serif") ?: "Serif")
    val fontFamilyType = _fontFamilyType.asStateFlow()

    init {
        val database = AppDatabase.getDatabase(application)
        repository = HymnRepository(database.hymnDao(), application)

        // Initial check to seed default hymns if database is empty or not yet marked as seeded
        viewModelScope.launch {
            _isLoading.value = true
            try {
                val currentHymns = repository.allHymns.first()
                val isSeeded = sharedPrefs.getBoolean("database_seeded", false)
                if (currentHymns.isEmpty() || !isSeeded) {
                    repository.clearAll()
                    val defaultHymns = repository.getDefaultHymns()
                    repository.insertHymns(defaultHymns)
                    sharedPrefs.edit().putBoolean("database_seeded", true).apply()
                }
            } catch (e: Exception) {
                Log.e("HymnViewModel", "Error seeding database", e)
            } finally {
                _isLoading.value = false
            }
        }
    }

    @OptIn(ExperimentalCoroutinesApi::class)
    val hymnsList: StateFlow<List<HymnEntity>> = _searchQuery
        .flatMapLatest { query ->
            if (query.isBlank()) {
                repository.allHymns
            } else {
                repository.searchHymns(query)
            }
        }
        .stateIn(
            scope = viewModelScope,
            started = SharingStarted.WhileSubscribed(5000),
            initialValue = emptyList()
        )

    fun setSearchQuery(query: String) {
        _searchQuery.value = query
    }

    fun selectHymn(hymn: HymnEntity?) {
        _selectedHymn.value = hymn
        if (hymn != null) {
            sharedPrefs.edit().putInt("selected_hymn_id", hymn.id).apply()
        } else {
            sharedPrefs.edit().remove("selected_hymn_id").apply()
        }
    }

    fun getSavedSelectedHymnId(): Int {
        return sharedPrefs.getInt("selected_hymn_id", -1)
    }

    fun toggleFavorite(hymn: HymnEntity) {
        viewModelScope.launch {
            val updated = hymn.copy(isFavorite = !hymn.isFavorite)
            repository.updateHymn(updated)
            if (_selectedHymn.value?.id == hymn.id) {
                _selectedHymn.value = updated
            }
        }
    }

    fun setFontSize(size: Float) {
        _fontSize.value = size
        sharedPrefs.edit().putFloat("font_size", size).apply()
    }

    fun setThemeMode(mode: String) {
        _themeMode.value = mode
        sharedPrefs.edit().putString("theme_mode", mode).apply()
    }

    fun setFontFamily(type: String) {
        _fontFamilyType.value = type
        sharedPrefs.edit().putString("font_family", type).apply()
    }

    fun importDocxFile(context: Context, uri: Uri) {
        viewModelScope.launch {
            _isLoading.value = true
            _importStatus.value = "Reading document..."
            try {
                val inputStream = context.contentResolver.openInputStream(uri)
                if (inputStream != null) {
                    val parsedHymns = withContext(Dispatchers.IO) {
                        DocxParser.parseDocx(inputStream)
                    }
                    if (parsedHymns.isNotEmpty()) {
                        val entities = parsedHymns.map {
                            HymnEntity(title = it.title, content = it.content)
                        }
                        // Clear existing hymns before importing new ones to make it a fresh import
                        repository.clearAll()
                        repository.insertHymns(entities)
                        _importStatus.value = "Successfully imported ${entities.size} hymns!"
                        
                        // Select the first hymn
                        val firstHymn = repository.allHymns.stateIn(this).value.firstOrNull() ?: entities.firstOrNull()
                        if (firstHymn != null) {
                            _selectedHymn.value = firstHymn
                        }
                    } else {
                        _importStatus.value = "No hymns found in the document. Check file formatting."
                    }
                } else {
                    _importStatus.value = "Failed to open selected file."
                }
            } catch (e: Exception) {
                Log.e("HymnViewModel", "Import failed", e)
                _importStatus.value = "Import failed: ${e.localizedMessage}"
            } finally {
                _isLoading.value = false
            }
        }
    }

    fun clearImportStatus() {
        _importStatus.value = null
    }

    fun restoreDefaultHymns() {
        viewModelScope.launch {
            _isLoading.value = true
            repository.clearAll()
            val defaultHymns = repository.getDefaultHymns()
            repository.insertHymns(defaultHymns)
            sharedPrefs.edit().putBoolean("database_seeded", true).apply()
            _selectedHymn.value = defaultHymns.firstOrNull()
            _isLoading.value = false
            _importStatus.value = "Default hymns restored."
        }
    }

    fun clearAllHymns() {
        viewModelScope.launch {
            repository.clearAll()
            sharedPrefs.edit().putBoolean("database_seeded", false).apply()
            _selectedHymn.value = null
            _importStatus.value = "All hymns cleared."
        }
    }
}

class HymnViewModelFactory(private val application: Application) : ViewModelProvider.Factory {
    override fun <T : ViewModel> create(modelClass: Class<T>): T {
        if (modelClass.isAssignableFrom(HymnViewModel::class.java)) {
            @Suppress("UNCHECKED_CAST")
            return HymnViewModel(application) as T
        }
        throw IllegalArgumentException("Unknown ViewModel class")
    }
}
