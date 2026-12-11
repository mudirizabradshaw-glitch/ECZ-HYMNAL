package com.example.data

import kotlinx.coroutines.flow.Flow

class HymnRepository(private val hymnDao: HymnDao, private val context: android.content.Context) {

    val allHymns: Flow<List<HymnEntity>> = hymnDao.getAllHymns()

    fun searchHymns(query: String): Flow<List<HymnEntity>> {
        val formattedQuery = "%$query%"
        return hymnDao.searchHymns(formattedQuery)
    }

    suspend fun insertHymn(hymn: HymnEntity): Long = hymnDao.insertHymn(hymn)

    suspend fun insertHymns(hymns: List<HymnEntity>) = hymnDao.insertHymns(hymns)

    suspend fun updateHymn(hymn: HymnEntity) = hymnDao.updateHymn(hymn)

    suspend fun deleteHymn(hymn: HymnEntity) = hymnDao.deleteHymn(hymn)

    suspend fun clearAll() = hymnDao.deleteAllHymns()

    suspend fun seedDefaultHymnsIfEmpty() {
        // We'll let the ViewModel call this if the current list of hymns is empty.
    }

    fun getDefaultHymns(): List<HymnEntity> {
        return try {
            val jsonString = context.assets.open("hymns.json").bufferedReader().use { it.readText() }
            val jsonArray = org.json.JSONArray(jsonString)
            val list = mutableListOf<HymnEntity>()
            for (i in 0 until jsonArray.length()) {
                val obj = jsonArray.getJSONObject(i)
                val id = obj.optInt("id", 0)
                val title = obj.optString("title", "")
                val content = obj.optString("content", "")
                list.add(HymnEntity(id = id, title = title, content = content))
            }
            if (list.isEmpty()) {
                getFallbackHymns()
            } else {
                list
            }
        } catch (e: Exception) {
            android.util.Log.e("HymnRepository", "Failed to load hymns.json from assets, falling back", e)
            getFallbackHymns()
        }
    }

    private fun getFallbackHymns(): List<HymnEntity> {
        return listOf(
            HymnEntity(
                title = "Hymn 1: Amazing Grace",
                content = "Amazing grace! How sweet the sound\n" +
                        "That saved a wretch like me!\n" +
                        "I once was lost, but now am found;\n" +
                        "Was blind, but now I see.\n\n" +
                        "'Twas grace that taught my heart to fear,\n" +
                        "And grace my fears relieved;\n" +
                        "How precious did that grace appear\n" +
                        "The hour I first believed!\n\n" +
                        "Through many dangers, toils and snares,\n" +
                        "I have already come;\n" +
                        "This grace has brought me safe thus far,\n" +
                        "And grace will lead me home.\n\n" +
                        "The Lord has promised good to me,\n" +
                        "His Word my hope secures;\n" +
                        "He will my Shield and Portion be,\n" +
                        "As long as life endures."
            ),
            HymnEntity(
                title = "Hymn 2: How Great Thou Art",
                content = "O Lord my God, when I in awesome wonder\n" +
                        "Consider all the worlds Thy hands have made,\n" +
                        "I see the stars, I hear the rolling thunder,\n" +
                        "Thy pow'r throughout the universe displayed.\n\n" +
                        "Refrain:\n" +
                        "Then sings my soul, my Savior God, to Thee;\n" +
                        "How great Thou art, how great Thou art!\n" +
                        "Then sings my soul, my Savior God, to Thee;\n" +
                        "How great Thou art, how great Thou art!\n\n" +
                        "When through the woods and forest glades I wander,\n" +
                        "And hear the birds sing sweetly in the trees;\n" +
                        "When I look down from lofty mountain grandeur,\n" +
                        "And hear the brook and feel the gentle breeze.\n\n" +
                        "And when I think that God, His Son not sparing,\n" +
                        "Sent Him to die, I scarce can take it in;\n" +
                        "That on the cross, my burden gladly bearing,\n" +
                        "He bled and died to take away my sin."
            ),
            HymnEntity(
                title = "Hymn 3: Be Thou My Vision",
                content = "Be Thou my Vision, O Lord of my heart;\n" +
                        "Naught be all else to me, save that Thou art;\n" +
                        "Thou my best thought, by day or by night,\n" +
                        "Waking or sleeping, Thy presence my light.\n\n" +
                        "Be Thou my Wisdom, and Thou my true Word;\n" +
                        "I ever with Thee and Thou with me, Lord;\n" +
                        "Thou my great Father, I Thy true son;\n" +
                        "Thou in me dwelling, and I with Thee one.\n\n" +
                        "Riches I heed not, nor man’s empty praise,\n" +
                        "Thou mine inheritance, now and always;\n" +
                        "Thou and Thou only, first in my heart,\n" +
                        "High King of heaven, my Treasure Thou art.\n\n" +
                        "High King of heaven, my victory won,\n" +
                        "May I reach heaven’s joys, O bright heav’n’s Sun!\n" +
                        "Heart of my own heart, whatever befall,\n" +
                        "Still be my Vision, O Ruler of all."
            ),
            HymnEntity(
                title = "Hymn 4: It Is Well With My Soul",
                content = "When peace, like a river, attendeth my way,\n" +
                        "When sorrows like sea billows roll;\n" +
                        "Whatever my lot, Thou hast taught me to say,\n" +
                        "It is well, it is well with my soul.\n\n" +
                        "Refrain:\n" +
                        "It is well with my soul,\n" +
                        "It is well, it is well with my soul.\n\n" +
                        "Though Satan should buffet, though trials should come,\n" +
                        "Let this blest assurance control,\n" +
                        "That Christ has regarded my helpless estate,\n" +
                        "And has shed His own blood for my soul.\n\n" +
                        "My sin—oh, the bliss of this glorious thought!—\n" +
                        "My sin, not in part, but the whole,\n" +
                        "Is nailed to the cross, and I bear it no more,\n" +
                        "Praise the Lord, praise the Lord, O my soul!"
            ),
            HymnEntity(
                title = "Hymn 5: Abide With Me",
                content = "Abide with me; fast falls the eventide;\n" +
                        "The darkness deepens; Lord, with me abide;\n" +
                        "When other helpers fail and comforts flee,\n" +
                        "Help of the helpless, O abide with me.\n\n" +
                        "Swift to its close ebbs out life’s little day;\n" +
                        "Earth’s joys grow dim, its glories pass away;\n" +
                        "Change and decay in all around I see;\n" +
                        "O Thou who changest not, abide with me.\n\n" +
                        "I need Thy presence every passing hour;\n" +
                        "What but Thy grace can foil the tempter’s pow’r?\n" +
                        "Who, like Thyself, my guide and stay can be?\n" +
                        "Through cloud and sunshine, Lord, abide with me.\n\n" +
                        "I fear no foe, with Thee at hand to bless;\n" +
                        "Ills have no weight, and tears no bitterness.\n" +
                        "Where is death’s sting? Where, grave, thy victory?\n" +
                        "I triumph still, if Thou abide with me."
            ),
            HymnEntity(
                title = "Hymn 6: Great Is Thy Faithfulness",
                content = "Great Is Thy faithfulness, O God my Father,\n" +
                        "There is no shadow of turning with Thee;\n" +
                        "Thou changest not, Thy compassions, they fail not;\n" +
                        "As Thou hast been Thou forever wilt be.\n\n" +
                        "Refrain:\n" +
                        "Great Is Thy faithfulness! Great Is Thy faithfulness!\n" +
                        "Morning by morning new mercies I see;\n" +
                        "All I have needed Thy hand hath provided—\n" +
                        "Great Is Thy faithfulness, Lord, unto me!\n\n" +
                        "Summer and winter, and springtime and harvest,\n" +
                        "Sun, moon and stars in their courses above,\n" +
                        "Join with all nature in manifold witness\n" +
                        "To Thy great faithfulness, mercy and love."
            ),
            HymnEntity(
                title = "Hymn 7: Holy, Holy, Holy",
                content = "Holy, holy, holy! Lord God Almighty!\n" +
                        "Early in the morning our song shall rise to Thee;\n" +
                        "Holy, holy, holy, merciful and mighty!\n" +
                        "God in three Persons, blessed Trinity!\n\n" +
                        "Holy, holy, holy! All the saints adore Thee,\n" +
                        "Casting down their golden crowns around the glassy sea;\n" +
                        "Cherubim and seraphim falling down before Thee,\n" +
                        "Who wert, and art, and evermore shalt be.\n\n" +
                        "Holy, holy, holy! Though the darkness hide Thee,\n" +
                        "Though the eye of sinful man Thy glory may not see;\n" +
                        "Only Thou art holy; there is none beside Thee,\n" +
                        "Perfect in pow’r, in love, and purity."
            )
        )
    }
}
