package com.example.ui

import android.widget.Toast
import androidx.activity.compose.rememberLauncherForActivityResult
import androidx.activity.result.contract.ActivityResultContracts
import androidx.compose.animation.AnimatedVisibility
import androidx.compose.animation.core.animateDpAsState
import androidx.compose.animation.expandHorizontally
import androidx.compose.animation.fadeIn
import androidx.compose.animation.fadeOut
import androidx.compose.animation.shrinkHorizontally
import androidx.compose.foundation.Image
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxHeight
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.layout.widthIn
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.verticalScroll
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.Book
import androidx.compose.material.icons.filled.Star
import androidx.compose.material.icons.filled.StarBorder
import androidx.compose.material.icons.filled.Clear
import androidx.compose.material.icons.filled.Close
import androidx.compose.material.icons.filled.Description
import androidx.compose.material.icons.filled.FileOpen
import androidx.compose.material.icons.filled.FormatSize
import androidx.compose.material.icons.filled.Info
import androidx.compose.material.icons.filled.Menu
import androidx.compose.material.icons.filled.MenuOpen
import androidx.compose.material.icons.filled.MusicNote
import androidx.compose.material.icons.filled.Email
import androidx.compose.material.icons.filled.LocationOn
import androidx.compose.material.icons.filled.Phone
import androidx.compose.material.icons.filled.Refresh
import androidx.compose.material.icons.filled.Search
import androidx.compose.material.icons.filled.Settings
import androidx.compose.material3.Button
import androidx.compose.material3.ButtonDefaults
import androidx.compose.material3.Card
import androidx.compose.material3.CardDefaults
import androidx.compose.material3.CircularProgressIndicator
import androidx.compose.material3.Divider
import androidx.compose.material3.HorizontalDivider
import androidx.compose.material3.ExperimentalMaterial3Api
import androidx.compose.material3.Icon
import androidx.compose.material3.IconButton
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.ModalBottomSheet
import androidx.compose.material3.OutlinedButton
import androidx.compose.material3.OutlinedTextField
import androidx.compose.material3.OutlinedTextFieldDefaults
import androidx.compose.material3.Scaffold
import androidx.compose.material3.Slider
import androidx.compose.material3.Surface
import androidx.compose.material3.Text
import androidx.compose.material3.TextButton
import androidx.compose.material3.TopAppBar
import androidx.compose.material3.TopAppBarDefaults
import androidx.compose.material3.rememberModalBottomSheetState
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.collectAsState
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.draw.shadow
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.layout.ContentScale
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.platform.testTag
import androidx.compose.ui.res.painterResource
import androidx.compose.ui.text.font.FontFamily
import androidx.compose.ui.text.font.FontStyle
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.example.data.HymnEntity
import com.example.viewmodel.HymnViewModel

private data class ThemeColors(
    val background: Color,
    val text: Color,
    val card: Color,
    val accent: Color,
    val sidebar: Color,
    val topBar: Color
)

@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun HymnApp(viewModel: HymnViewModel) {
    val context = LocalContext.current
    
    // States from ViewModel
    val hymns by viewModel.hymnsList.collectAsState()
    val selectedHymn by viewModel.selectedHymn.collectAsState()
    val searchQuery by viewModel.searchQuery.collectAsState()
    val isLoading by viewModel.isLoading.collectAsState()
    val importStatus by viewModel.importStatus.collectAsState()
    
    // Settings States
    val fontSizeValue by viewModel.fontSize.collectAsState()
    val themeMode by viewModel.themeMode.collectAsState()
    val fontFamilyType by viewModel.fontFamilyType.collectAsState()
    
    // UI states
    var isSidebarOpen by remember { mutableStateOf(true) }
    var showSettingsSheet by remember { mutableStateOf(false) }
    var showFavoritesOnly by remember { mutableStateOf(false) }
    
    // Theme Colors mapping
    val (backgroundColor, textColor, cardColor, accentColor, sidebarColor, topBarColor) = when (themeMode) {
        "red_gold_blue" -> ThemeColors(
            background = Color(0xFF0F172A), // Deep Navy Blue
            text = Color(0xFFFFFBEB), // Warm Gold-Ivory
            card = Color(0xFF7F1D1D), // Deep Red
            accent = Color(0xFFFBBF24), // Radiant Gold
            sidebar = Color(0xFF111827), // Midnight Blue/Dark Sidebar
            topBar = Color(0xFF1E293B)  // Slate/Royal Blue TopBar
        )
        "dark" -> ThemeColors(
            background = Color(0xFF121212), // Background
            text = Color(0xFFE0E0E0), // Text
            card = Color(0xFF1E1E1E), // Card
            accent = Color(0xFFBB86FC), // Accent
            sidebar = Color(0xFF1B1B1B), // Sidebar
            topBar = Color(0xFF1E1E1E)  // TopBar
        )
        "sepia" -> ThemeColors(
            background = Color(0xFFFBF0D9), // Background (Warm Paper)
            text = Color(0xFF3C2F2F), // Text (Charcoal Coffee)
            card = Color(0xFFF1E4C3), // Card
            accent = Color(0xFF8C6239), // Accent
            sidebar = Color(0xFFF4EAD4), // Sidebar
            topBar = Color(0xFFEFE2C5)  // TopBar
        )
        else -> ThemeColors(
            background = Color(0xFFFCFDF6), // Background (Crisp Light)
            text = Color(0xFF1A1C18), // Text
            card = Color(0xFFF0F1EB), // Card
            accent = Color(0xFF386B01), // Accent
            sidebar = Color(0xFFF3F4ED), // Sidebar
            topBar = Color(0xFFE9EAE3)  // TopBar
        )
    }

    val selectedFontFamily = when (fontFamilyType) {
        "Sans" -> FontFamily.SansSerif
        "Monospace" -> FontFamily.Monospace
        else -> FontFamily.Serif
    }

    // Launcher for Docx Import
    val docxLauncher = rememberLauncherForActivityResult(
        contract = ActivityResultContracts.GetContent()
    ) { uri ->
        uri?.let {
            viewModel.importDocxFile(context, it)
        }
    }

    // Auto-dismiss import feedback via Toast
    LaunchedEffect(importStatus) {
        importStatus?.let {
            Toast.makeText(context, it, Toast.LENGTH_LONG).show()
            viewModel.clearImportStatus()
        }
    }

    // Adjust sidebar behavior based on screen space or initialization
    LaunchedEffect(hymns) {
        if (selectedHymn == null && hymns.isNotEmpty()) {
            val savedId = viewModel.getSavedSelectedHymnId()
            val savedHymn = hymns.find { it.id == savedId }
            viewModel.selectHymn(savedHymn ?: hymns.first())
        }
    }

    Scaffold(
        modifier = Modifier.fillMaxSize(),
        topBar = {
            TopAppBar(
                title = {
                    Text(
                        text = selectedHymn?.title ?: "TECZ Hymnbook",
                        fontFamily = selectedFontFamily,
                        fontWeight = FontWeight.Bold,
                        fontSize = 20.sp,
                        color = textColor,
                        maxLines = 1,
                        overflow = TextOverflow.Ellipsis
                    )
                },
                navigationIcon = {
                    IconButton(
                        onClick = { isSidebarOpen = !isSidebarOpen },
                        modifier = Modifier.testTag("sidebar_toggle_button")
                    ) {
                        Icon(
                            imageVector = if (isSidebarOpen) Icons.Default.MenuOpen else Icons.Default.Menu,
                            contentDescription = "Toggle Sidebar",
                            tint = textColor
                        )
                    }
                },
                actions = {
                    IconButton(
                        onClick = { showSettingsSheet = true },
                        modifier = Modifier.testTag("settings_button")
                    ) {
                        Icon(
                            imageVector = Icons.Default.Settings,
                            contentDescription = "Settings",
                            tint = textColor
                        )
                    }
                },
                colors = TopAppBarDefaults.topAppBarColors(
                    containerColor = topBarColor
                ),
                modifier = Modifier.shadow(2.dp)
            )
        }
    ) { innerPadding ->
        Row(
            modifier = Modifier
                .fillMaxSize()
                .padding(innerPadding)
                .background(backgroundColor)
        ) {
            // Sidebar Panel (Collapsible)
            AnimatedVisibility(
                visible = isSidebarOpen,
                enter = expandHorizontally() + fadeIn(),
                exit = shrinkHorizontally() + fadeOut()
            ) {
                Column(
                    modifier = Modifier
                        .fillMaxHeight()
                        .width(320.dp)
                        .background(sidebarColor)
                        .border(1.dp, textColor.copy(alpha = 0.08f))
                        .padding(horizontal = 12.dp, vertical = 8.dp)
                ) {
                    // Church Logo & Header
                    Row(
                        modifier = Modifier
                            .fillMaxWidth()
                            .padding(vertical = 12.dp, horizontal = 4.dp),
                        verticalAlignment = Alignment.CenterVertically
                    ) {
                        Image(
                            painter = painterResource(id = com.example.R.drawable.church_logo_1783086463262),
                            contentDescription = "Church Logo",
                            modifier = Modifier
                                .size(56.dp)
                                .clip(CircleShape)
                                .border(2.dp, accentColor, CircleShape),
                            contentScale = ContentScale.Crop
                        )
                        Spacer(modifier = Modifier.width(12.dp))
                        Column {
                            Text(
                                text = "TECZ",
                                fontFamily = selectedFontFamily,
                                fontWeight = FontWeight.Bold,
                                fontSize = 16.sp,
                                color = textColor,
                                lineHeight = 18.sp
                            )
                            Text(
                                text = "Hymnbook",
                                fontFamily = selectedFontFamily,
                                fontWeight = FontWeight.SemiBold,
                                fontSize = 14.sp,
                                color = accentColor,
                                lineHeight = 16.sp
                            )
                        }
                    }
                    Divider(color = textColor.copy(alpha = 0.08f), modifier = Modifier.padding(bottom = 8.dp))

                    // Search Bar
                    OutlinedTextField(
                        value = searchQuery,
                        onValueChange = { viewModel.setSearchQuery(it) },
                        placeholder = { Text("Search title or verse...", color = textColor.copy(alpha = 0.5f)) },
                        leadingIcon = {
                            Icon(
                                imageVector = Icons.Default.Search,
                                contentDescription = "Search Icon",
                                tint = textColor.copy(alpha = 0.6f)
                            )
                        },
                        trailingIcon = {
                            if (searchQuery.isNotEmpty()) {
                                IconButton(onClick = { viewModel.setSearchQuery("") }) {
                                    Icon(
                                        imageVector = Icons.Default.Clear,
                                        contentDescription = "Clear search",
                                        tint = textColor.copy(alpha = 0.6f)
                                    )
                                }
                            }
                        },
                        modifier = Modifier
                            .fillMaxWidth()
                            .padding(vertical = 8.dp)
                            .testTag("search_bar_input"),
                        singleLine = true,
                        shape = RoundedCornerShape(24.dp),
                        colors = OutlinedTextFieldDefaults.colors(
                            focusedTextColor = textColor,
                            unfocusedTextColor = textColor,
                            focusedBorderColor = accentColor,
                            unfocusedBorderColor = textColor.copy(alpha = 0.2f),
                            focusedContainerColor = cardColor,
                            unfocusedContainerColor = cardColor
                        )
                    )

                    Spacer(modifier = Modifier.height(4.dp))

                    // Bookmarking Filter Selector Tabs
                    Row(
                        modifier = Modifier
                            .fillMaxWidth()
                            .padding(vertical = 8.dp),
                        horizontalArrangement = Arrangement.spacedBy(8.dp)
                    ) {
                        val activeTabColor = accentColor
                        val inactiveTabColor = cardColor
                        val selectedTextColor = if (themeMode == "red_gold_blue") cardColor else backgroundColor

                        // All Hymns Tab
                        Box(
                            modifier = Modifier
                                .weight(1f)
                                .height(38.dp)
                                .clip(RoundedCornerShape(19.dp))
                                .background(if (!showFavoritesOnly) activeTabColor else inactiveTabColor)
                                .clickable { showFavoritesOnly = false }
                                .testTag("all_hymns_tab"),
                            contentAlignment = Alignment.Center
                        ) {
                            Text(
                                text = "All Hymns",
                                fontSize = 13.sp,
                                fontWeight = FontWeight.Bold,
                                fontFamily = selectedFontFamily,
                                color = if (!showFavoritesOnly) selectedTextColor else textColor.copy(alpha = 0.8f)
                            )
                        }

                        // Favorites Tab
                        val favoritesCount = hymns.count { it.isFavorite }
                        Box(
                            modifier = Modifier
                                .weight(1f)
                                .height(38.dp)
                                .clip(RoundedCornerShape(19.dp))
                                .background(if (showFavoritesOnly) activeTabColor else inactiveTabColor)
                                .clickable { showFavoritesOnly = true }
                                .testTag("favorites_tab"),
                            contentAlignment = Alignment.Center
                        ) {
                            Row(
                                verticalAlignment = Alignment.CenterVertically,
                                horizontalArrangement = Arrangement.Center
                            ) {
                                Icon(
                                    imageVector = if (showFavoritesOnly) Icons.Default.Star else Icons.Default.StarBorder,
                                    contentDescription = null,
                                    tint = if (showFavoritesOnly) selectedTextColor else textColor.copy(alpha = 0.6f),
                                    modifier = Modifier.size(16.dp)
                                )
                                Spacer(modifier = Modifier.width(6.dp))
                                Text(
                                    text = "Favorites ($favoritesCount)",
                                    fontSize = 13.sp,
                                    fontWeight = FontWeight.Bold,
                                    fontFamily = selectedFontFamily,
                                    color = if (showFavoritesOnly) selectedTextColor else textColor.copy(alpha = 0.8f)
                                )
                            }
                        }
                    }

                    Spacer(modifier = Modifier.height(4.dp))

                    // Hymns List
                    Box(modifier = Modifier.weight(1f)) {
                        val displayedHymns = if (showFavoritesOnly) hymns.filter { it.isFavorite } else hymns
                        if (isLoading && hymns.isEmpty()) {
                            Box(
                                modifier = Modifier.fillMaxSize(),
                                contentAlignment = Alignment.Center
                            ) {
                                CircularProgressIndicator(color = accentColor)
                            }
                        } else if (displayedHymns.isEmpty()) {
                            Column(
                                modifier = Modifier
                                    .fillMaxSize()
                                    .padding(16.dp),
                                horizontalAlignment = Alignment.CenterHorizontally,
                                verticalArrangement = Arrangement.Center
                            ) {
                                Icon(
                                    imageVector = if (showFavoritesOnly) Icons.Default.StarBorder else Icons.Default.Book,
                                    contentDescription = null,
                                    tint = textColor.copy(alpha = 0.3f),
                                    modifier = Modifier.size(48.dp)
                                )
                                Spacer(modifier = Modifier.height(8.dp))
                                Text(
                                    text = if (showFavoritesOnly) "No favorites yet" else "No hymns found",
                                    color = textColor.copy(alpha = 0.6f),
                                    fontSize = 14.sp,
                                    textAlign = TextAlign.Center,
                                    fontWeight = FontWeight.SemiBold
                                )
                                if (showFavoritesOnly) {
                                    Spacer(modifier = Modifier.height(4.dp))
                                    Text(
                                        text = "Tap the star icon on any hymn to add it to your favorites.",
                                        color = textColor.copy(alpha = 0.45f),
                                        fontSize = 12.sp,
                                        textAlign = TextAlign.Center
                                    )
                                }
                            }
                        } else {
                            LazyColumn(
                                modifier = Modifier.fillMaxSize(),
                                verticalArrangement = Arrangement.spacedBy(6.dp)
                            ) {
                                items(displayedHymns, key = { it.id }) { hymn ->
                                    val isSelected = hymn.id == selectedHymn?.id
                                    HymnListItem(
                                        hymn = hymn,
                                        isSelected = isSelected,
                                        textColor = textColor,
                                        accentColor = accentColor,
                                        cardColor = if (isSelected) accentColor.copy(alpha = 0.15f) else cardColor,
                                        fontFamily = selectedFontFamily,
                                        onSelect = {
                                            viewModel.selectHymn(hymn)
                                            isSidebarOpen = false
                                        },
                                        onFavoriteToggle = {
                                            viewModel.toggleFavorite(hymn)
                                        }
                                    )
                                }
                            }
                        }
                    }

                    // Sidebar Footer Actions
                    Divider(color = textColor.copy(alpha = 0.08f), modifier = Modifier.padding(vertical = 8.dp))
                    
                    Row(
                        modifier = Modifier.fillMaxWidth(),
                        horizontalArrangement = Arrangement.SpaceBetween,
                        verticalAlignment = Alignment.CenterVertically
                    ) {
                        OutlinedButton(
                            onClick = { docxLauncher.launch("application/vnd.openxmlformats-officedocument.wordprocessingml.document") },
                            shape = RoundedCornerShape(12.dp),
                            colors = ButtonDefaults.outlinedButtonColors(
                                contentColor = accentColor
                            ),
                            modifier = Modifier
                                .weight(1f)
                                .padding(end = 4.dp)
                                .testTag("import_docx_button"),
                            contentPadding = androidx.compose.foundation.layout.PaddingValues(horizontal = 6.dp, vertical = 4.dp)
                        ) {
                            Icon(Icons.Default.FileOpen, contentDescription = null, modifier = Modifier.size(16.dp))
                            Spacer(modifier = Modifier.width(4.dp))
                            Text("Import .docx", fontSize = 11.sp, maxLines = 1)
                        }

                        TextButton(
                            onClick = { viewModel.restoreDefaultHymns() },
                            colors = ButtonDefaults.textButtonColors(
                                contentColor = textColor.copy(alpha = 0.6f)
                            ),
                            modifier = Modifier.padding(start = 4.dp)
                        ) {
                            Icon(Icons.Default.Refresh, contentDescription = null, modifier = Modifier.size(14.dp))
                            Spacer(modifier = Modifier.width(2.dp))
                            Text("Reset", fontSize = 11.sp)
                        }
                    }
                }
            }

            // Main Reader Panel
            Box(
                modifier = Modifier
                    .weight(1f)
                    .fillMaxHeight()
                    .padding(16.dp)
            ) {
                if (isSidebarOpen) {
                    // Church Logo and Welcome screen shown when sidebar is open
                    Column(
                        modifier = Modifier
                            .fillMaxSize()
                            .verticalScroll(rememberScrollState())
                            .padding(24.dp),
                        horizontalAlignment = Alignment.CenterHorizontally,
                        verticalArrangement = Arrangement.Center
                    ) {
                        Image(
                            painter = painterResource(id = com.example.R.drawable.church_logo_1783086463262),
                            contentDescription = "Church Logo",
                            modifier = Modifier
                                .size(160.dp)
                                .clip(CircleShape)
                                .border(3.dp, accentColor, CircleShape),
                            contentScale = ContentScale.Crop
                        )
                        Spacer(modifier = Modifier.height(24.dp))
                        Text(
                            text = "Evangelical Church Zimbabwe",
                            fontFamily = selectedFontFamily,
                            fontWeight = FontWeight.Bold,
                            fontSize = 22.sp,
                            color = textColor,
                            textAlign = TextAlign.Center
                        )
                        Spacer(modifier = Modifier.height(8.dp))
                        Text(
                            text = "TECZ Hymnbook Companion",
                            fontFamily = selectedFontFamily,
                            fontWeight = FontWeight.Medium,
                            fontSize = 16.sp,
                            color = accentColor,
                            textAlign = TextAlign.Center
                        )
                        Spacer(modifier = Modifier.height(16.dp))
                        Text(
                            text = "Select a hymn from the sidebar, then close the sidebar using the top menu toggle to read in distraction-free full-screen mode.",
                            fontFamily = selectedFontFamily,
                            fontSize = 13.sp,
                            color = textColor.copy(alpha = 0.7f),
                            textAlign = TextAlign.Center,
                            modifier = Modifier.widthIn(max = 340.dp),
                            lineHeight = 18.sp
                        )
                    }
                } else if (selectedHymn != null) {
                    val hymn = selectedHymn!!
                    Column(
                        modifier = Modifier
                            .fillMaxSize()
                            .verticalScroll(rememberScrollState())
                            .testTag("hymn_reading_content"),
                        horizontalAlignment = Alignment.CenterHorizontally
                    ) {
                        Spacer(modifier = Modifier.height(16.dp))
                        
                        // Header info
                        Icon(
                            imageVector = Icons.Default.MusicNote,
                            contentDescription = null,
                            tint = accentColor.copy(alpha = 0.6f),
                            modifier = Modifier.size(36.dp)
                        )
                        Spacer(modifier = Modifier.height(8.dp))

                        Text(
                            text = hymn.title,
                            fontFamily = selectedFontFamily,
                            fontWeight = FontWeight.Bold,
                            fontSize = (fontSizeValue + 4).sp,
                            color = textColor,
                            textAlign = TextAlign.Center,
                            modifier = Modifier.padding(horizontal = 16.dp)
                        )

                        IconButton(
                            onClick = { viewModel.toggleFavorite(hymn) },
                            modifier = Modifier.padding(top = 4.dp)
                        ) {
                            Icon(
                                imageVector = if (hymn.isFavorite) Icons.Default.Star else Icons.Default.StarBorder,
                                contentDescription = "Toggle Bookmark",
                                tint = accentColor,
                                modifier = Modifier.size(28.dp)
                            )
                        }

                        Spacer(modifier = Modifier.height(16.dp))
                        Divider(
                            color = textColor.copy(alpha = 0.1f),
                            modifier = Modifier
                                .widthIn(max = 200.dp)
                                .padding(vertical = 8.dp)
                        )
                        Spacer(modifier = Modifier.height(16.dp))

                        // Hymn Lyrics Content
                        Text(
                            text = hymn.content,
                            fontFamily = selectedFontFamily,
                            fontSize = fontSizeValue.sp,
                            color = textColor,
                            lineHeight = (fontSizeValue * 1.55).sp,
                            textAlign = TextAlign.Center,
                            modifier = Modifier
                                .fillMaxWidth()
                                .padding(horizontal = 24.dp)
                        )

                        Spacer(modifier = Modifier.height(48.dp))
                    }
                } else {
                    // Empty reading panel state
                    Column(
                        modifier = Modifier.fillMaxSize(),
                        verticalArrangement = Arrangement.Center,
                        horizontalAlignment = Alignment.CenterHorizontally
                    ) {
                        Icon(
                            imageVector = Icons.Default.Description,
                            contentDescription = null,
                            tint = textColor.copy(alpha = 0.15f),
                            modifier = Modifier.size(80.dp)
                        )
                        Spacer(modifier = Modifier.height(16.dp))
                        Text(
                            text = "Welcome to TECZ Hymnbook",
                            fontWeight = FontWeight.Bold,
                            fontSize = 20.sp,
                            fontFamily = selectedFontFamily,
                            color = textColor.copy(alpha = 0.7f)
                        )
                        Spacer(modifier = Modifier.height(8.dp))
                        Text(
                            text = "Select a hymn from the collapsible list on the left\nor import a Word document (.docx) of hymns in Settings.",
                            fontSize = 14.sp,
                            color = textColor.copy(alpha = 0.5f),
                            textAlign = TextAlign.Center,
                            modifier = Modifier.padding(horizontal = 32.dp)
                        )
                    }
                }
            }
        }
    }

    // Settings Bottom Sheet
    if (showSettingsSheet) {
        val sheetState = rememberModalBottomSheetState()
        ModalBottomSheet(
            onDismissRequest = { showSettingsSheet = false },
            sheetState = sheetState,
            containerColor = cardColor
        ) {
            Column(
                modifier = Modifier
                    .fillMaxWidth()
                    .padding(24.dp)
                    .verticalScroll(rememberScrollState())
            ) {
                Row(
                    modifier = Modifier.fillMaxWidth(),
                    horizontalArrangement = Arrangement.SpaceBetween,
                    verticalAlignment = Alignment.CenterVertically
                ) {
                    Text(
                        text = "Reader Settings",
                        fontWeight = FontWeight.Bold,
                        fontSize = 18.sp,
                        color = textColor
                    )
                    IconButton(onClick = { showSettingsSheet = false }) {
                        Icon(Icons.Default.Close, contentDescription = "Close", tint = textColor)
                    }
                }

                Divider(color = textColor.copy(alpha = 0.1f), modifier = Modifier.padding(vertical = 12.dp))

                // Font Size Selector
                Row(
                    modifier = Modifier.fillMaxWidth(),
                    verticalAlignment = Alignment.CenterVertically
                ) {
                    Icon(Icons.Default.FormatSize, contentDescription = null, tint = textColor, modifier = Modifier.size(20.dp))
                    Spacer(modifier = Modifier.width(8.dp))
                    Text("Font Size: ${fontSizeValue.toInt()}sp", color = textColor, fontSize = 14.sp)
                }
                Slider(
                    value = fontSizeValue,
                    onValueChange = { viewModel.setFontSize(it) },
                    valueRange = 14f..32f,
                    steps = 8,
                    modifier = Modifier.fillMaxWidth()
                )

                Spacer(modifier = Modifier.height(16.dp))

                // Font Family Selector
                Text("Typography Theme", fontWeight = FontWeight.SemiBold, fontSize = 14.sp, color = textColor)
                Spacer(modifier = Modifier.height(8.dp))
                Row(
                    modifier = Modifier.fillMaxWidth(),
                    horizontalArrangement = Arrangement.spacedBy(8.dp)
                ) {
                    listOf("Serif", "Sans", "Monospace").forEach { font ->
                        val isSelected = font == fontFamilyType
                        Box(
                            modifier = Modifier
                                .weight(1f)
                                .clip(RoundedCornerShape(8.dp))
                                .background(if (isSelected) accentColor else textColor.copy(alpha = 0.05f))
                                .clickable { viewModel.setFontFamily(font) }
                                .padding(vertical = 10.dp),
                            contentAlignment = Alignment.Center
                        ) {
                            Text(
                                text = font,
                                color = if (isSelected) Color.White else textColor,
                                fontWeight = FontWeight.Bold,
                                fontSize = 13.sp
                            )
                        }
                    }
                }

                Spacer(modifier = Modifier.height(20.dp))

                // Paper Theme Selector
                Text("Reading Theme", fontWeight = FontWeight.SemiBold, fontSize = 14.sp, color = textColor)
                Spacer(modifier = Modifier.height(8.dp))
                Row(
                    modifier = Modifier.fillMaxWidth(),
                    horizontalArrangement = Arrangement.spacedBy(8.dp)
                ) {
                listOf(
                    "red_gold_blue" to "Red & Gold",
                    "sepia" to "Sepia Paper",
                    "light" to "Crisp Light",
                    "dark" to "Midnight"
                ).forEach { (mode, label) ->
                    val isSelected = mode == themeMode
                    val buttonBg = when (mode) {
                        "red_gold_blue" -> Color(0xFF0F172A)
                        "sepia" -> Color(0xFFFBF0D9)
                        "light" -> Color(0xFFFCFDF6)
                        else -> Color(0xFF121212)
                    }
                    val buttonText = when (mode) {
                        "red_gold_blue" -> Color(0xFFFFFBEB)
                        "sepia" -> Color(0xFF3C2F2F)
                        "light" -> Color(0xFF1A1C18)
                        else -> Color(0xFFE0E0E0)
                    }
                        Box(
                            modifier = Modifier
                                .weight(1f)
                                .clip(RoundedCornerShape(8.dp))
                                .background(buttonBg)
                                .border(
                                    width = if (isSelected) 2.dp else 1.dp,
                                    color = if (isSelected) accentColor else textColor.copy(alpha = 0.15f),
                                    shape = RoundedCornerShape(8.dp)
                                )
                                .clickable { viewModel.setThemeMode(mode) }
                                .padding(vertical = 10.dp),
                            contentAlignment = Alignment.Center
                        ) {
                            Text(
                                text = label,
                                color = buttonText,
                                fontWeight = FontWeight.Bold,
                                fontSize = 13.sp
                            )
                        }
                    }
                }

                Spacer(modifier = Modifier.height(24.dp))

                // About / App Info Section
                Text(
                    text = "About",
                    fontWeight = FontWeight.SemiBold,
                    fontSize = 14.sp,
                    color = textColor,
                    modifier = Modifier.padding(bottom = 8.dp)
                )

                Card(
                    colors = CardDefaults.cardColors(containerColor = textColor.copy(alpha = 0.03f)),
                    shape = RoundedCornerShape(12.dp),
                    modifier = Modifier
                        .fillMaxWidth()
                        .padding(bottom = 20.dp)
                ) {
                    Column(
                        modifier = Modifier.padding(16.dp)
                    ) {
                        Row(
                            verticalAlignment = Alignment.CenterVertically
                        ) {
                            Icon(
                                imageVector = Icons.Default.Book,
                                contentDescription = null,
                                tint = accentColor,
                                modifier = Modifier.size(24.dp)
                            )
                            Spacer(modifier = Modifier.width(12.dp))
                            Column {
                                Text(
                                    text = "TECZ Hymnbook",
                                    fontWeight = FontWeight.Bold,
                                    fontSize = 16.sp,
                                    color = textColor
                                )
                                Text(
                                    text = "Version 1.2.0",
                                    fontSize = 11.sp,
                                    color = textColor.copy(alpha = 0.5f)
                                )
                            }
                        }

                        Spacer(modifier = Modifier.height(14.dp))

                        Text(
                            text = "The software program was made for the Evangelical Church Zimbabwe by Zcripta.",
                            fontSize = 13.sp,
                            fontWeight = FontWeight.Medium,
                            color = textColor.copy(alpha = 0.9f),
                            lineHeight = 18.sp
                        )

                        Spacer(modifier = Modifier.height(10.dp))

                        Text(
                            text = "This software remains the property of Zcripta. Zcripta reserves the right to revise or modify the source code of this program.",
                            fontSize = 11.sp,
                            color = textColor.copy(alpha = 0.65f),
                            lineHeight = 16.sp
                        )

                        Spacer(modifier = Modifier.height(12.dp))
                        HorizontalDivider(color = textColor.copy(alpha = 0.08f))
                        Spacer(modifier = Modifier.height(12.dp))

                        Text(
                            text = "\"Sing to him, sing praise to him; tell of all his wonderful acts.\" — Psalm 105:2",
                            fontSize = 11.sp,
                            fontStyle = androidx.compose.ui.text.font.FontStyle.Italic,
                            color = textColor.copy(alpha = 0.6f),
                            lineHeight = 15.sp
                        )
                    }
                }

                // Help, Support & Bug Reporting Section
                Text(
                    text = "Support & Bug Reporting",
                    fontWeight = FontWeight.SemiBold,
                    fontSize = 14.sp,
                    color = textColor,
                    modifier = Modifier.padding(bottom = 8.dp)
                )

                Card(
                    colors = CardDefaults.cardColors(containerColor = textColor.copy(alpha = 0.03f)),
                    shape = RoundedCornerShape(12.dp),
                    modifier = Modifier
                        .fillMaxWidth()
                        .padding(bottom = 20.dp)
                ) {
                    Column(
                        modifier = Modifier.padding(16.dp)
                    ) {
                        Text(
                            text = "Report bugs, send feedback, or contact the developer:",
                            fontSize = 12.sp,
                            fontWeight = FontWeight.Medium,
                            color = textColor.copy(alpha = 0.8f),
                            modifier = Modifier.padding(bottom = 12.dp)
                        )

                        Row(
                            verticalAlignment = Alignment.CenterVertically,
                            modifier = Modifier.padding(bottom = 8.dp)
                        ) {
                            Icon(
                                imageVector = Icons.Default.Email,
                                contentDescription = "Email Support",
                                tint = accentColor.copy(alpha = 0.8f),
                                modifier = Modifier.size(16.dp)
                            )
                            Spacer(modifier = Modifier.width(8.dp))
                            Text(
                                text = "mudirizabradshaw@gmail.com",
                                fontSize = 12.sp,
                                color = textColor
                            )
                        }

                        Row(
                            verticalAlignment = Alignment.CenterVertically,
                            modifier = Modifier.padding(bottom = 8.dp)
                        ) {
                            Icon(
                                imageVector = Icons.Default.Phone,
                                contentDescription = "Mobile Support",
                                tint = accentColor.copy(alpha = 0.8f),
                                modifier = Modifier.size(16.dp)
                            )
                            Spacer(modifier = Modifier.width(8.dp))
                            Text(
                                text = "0781123686",
                                fontSize = 12.sp,
                                color = textColor
                            )
                        }

                        Row(
                            verticalAlignment = Alignment.Top
                        ) {
                            Icon(
                                imageVector = Icons.Default.LocationOn,
                                contentDescription = "Address",
                                tint = accentColor.copy(alpha = 0.8f),
                                modifier = Modifier.size(16.dp)
                            )
                            Spacer(modifier = Modifier.width(8.dp))
                            Column {
                                Text(
                                    text = "15672 CBD Chinhoyi",
                                    fontSize = 12.sp,
                                    color = textColor
                                )
                                Text(
                                    text = "Zimbabwe",
                                    fontSize = 11.sp,
                                    color = textColor.copy(alpha = 0.6f)
                                )
                            }
                        }
                    }
                }

                // Help & Support Info
                Text(
                    text = "Help & Support",
                    fontWeight = FontWeight.SemiBold,
                    fontSize = 14.sp,
                    color = textColor,
                    modifier = Modifier.padding(bottom = 8.dp)
                )

                Card(
                    colors = CardDefaults.cardColors(containerColor = textColor.copy(alpha = 0.03f)),
                    shape = RoundedCornerShape(12.dp),
                    modifier = Modifier.fillMaxWidth()
                ) {
                    Row(
                        modifier = Modifier.padding(16.dp),
                        verticalAlignment = Alignment.Top
                    ) {
                        Icon(Icons.Default.Info, contentDescription = null, tint = accentColor, modifier = Modifier.size(20.dp))
                        Spacer(modifier = Modifier.width(12.dp))
                        Column {
                            Text(
                                text = "How to Import Custom Hymns",
                                fontWeight = FontWeight.Bold,
                                fontSize = 13.sp,
                                color = textColor
                            )
                            Spacer(modifier = Modifier.height(4.dp))
                            Text(
                                text = "Save your hymns as a Word document (.docx). Place each hymn title on a separate line starting with a number (e.g., '1. Hymn Title') or starting with 'Hymn', then write the verses below it. Use 'Import .docx' at the bottom of the sidebar to load them instantly.",
                                fontSize = 11.sp,
                                color = textColor.copy(alpha = 0.7f),
                                lineHeight = 15.sp
                            )
                        }
                    }
                }
                Spacer(modifier = Modifier.height(16.dp))
            }
        }
    }
}

@Composable
fun HymnListItem(
    hymn: HymnEntity,
    isSelected: Boolean,
    textColor: Color,
    accentColor: Color,
    cardColor: Color,
    fontFamily: FontFamily,
    onSelect: () -> Unit,
    onFavoriteToggle: () -> Unit
) {
    Card(
        modifier = Modifier
            .fillMaxWidth()
            .testTag("hymn_item_card_${hymn.id}")
            .clip(RoundedCornerShape(12.dp))
            .clickable { onSelect() },
        colors = CardDefaults.cardColors(containerColor = cardColor),
        shape = RoundedCornerShape(12.dp)
    ) {
        Row(
            modifier = Modifier
                .fillMaxWidth()
                .padding(horizontal = 12.dp, vertical = 10.dp),
            verticalAlignment = Alignment.CenterVertically,
            horizontalArrangement = Arrangement.SpaceBetween
        ) {
            Column(
                modifier = Modifier.weight(1f)
            ) {
                Text(
                    text = hymn.title,
                    fontWeight = if (isSelected) FontWeight.Bold else FontWeight.SemiBold,
                    fontSize = 15.sp,
                    fontFamily = fontFamily,
                    color = if (isSelected) accentColor else textColor,
                    maxLines = 1,
                    overflow = TextOverflow.Ellipsis
                )
                Spacer(modifier = Modifier.height(4.dp))
                Text(
                    text = hymn.content.replace("\n", " "),
                    fontSize = 12.sp,
                    fontFamily = fontFamily,
                    color = textColor.copy(alpha = 0.55f),
                    maxLines = 1,
                    overflow = TextOverflow.Ellipsis
                )
            }

            IconButton(
                onClick = { onFavoriteToggle() },
                modifier = Modifier.size(36.dp)
            ) {
                Icon(
                    imageVector = if (hymn.isFavorite) Icons.Default.Star else Icons.Default.StarBorder,
                    contentDescription = "Toggle bookmark",
                    tint = if (hymn.isFavorite) accentColor else textColor.copy(alpha = 0.35f),
                    modifier = Modifier.size(18.dp)
                )
            }
        }
    }
}
