package com.example.data

import androidx.room.Dao
import androidx.room.Delete
import androidx.room.Insert
import androidx.room.OnConflictStrategy
import androidx.room.Query
import androidx.room.Update
import kotlinx.coroutines.flow.Flow

@Dao
interface HymnDao {
    @Query("SELECT * FROM hymns ORDER BY id ASC")
    fun getAllHymns(): Flow<List<HymnEntity>>

    @Query("SELECT * FROM hymns WHERE title LIKE :query OR content LIKE :query ORDER BY id ASC")
    fun searchHymns(query: String): Flow<List<HymnEntity>>

    @Insert(onConflict = OnConflictStrategy.REPLACE)
    suspend fun insertHymn(hymn: HymnEntity): Long

    @Insert(onConflict = OnConflictStrategy.REPLACE)
    suspend fun insertHymns(hymns: List<HymnEntity>)

    @Update
    suspend fun updateHymn(hymn: HymnEntity)

    @Delete
    suspend fun deleteHymn(hymn: HymnEntity)

    @Query("DELETE FROM hymns")
    suspend fun deleteAllHymns()
}
