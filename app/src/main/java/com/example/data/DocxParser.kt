package com.example.data

import android.util.Log
import org.xmlpull.v1.XmlPullParser
import org.xmlpull.v1.XmlPullParserFactory
import java.io.InputStream
import java.util.zip.ZipInputStream

data class ParsedHymn(val title: String, val content: String)

object DocxParser {
    private const val TAG = "DocxParser"

    fun parseDocx(inputStream: InputStream): List<ParsedHymn> {
        val paragraphs = mutableListOf<String>()
        try {
            val zipInputStream = ZipInputStream(inputStream)
            var entry = zipInputStream.nextEntry
            while (entry != null) {
                if (entry.name == "word/document.xml") {
                    val factory = XmlPullParserFactory.newInstance()
                    factory.isNamespaceAware = true
                    val parser = factory.newPullParser()
                    parser.setInput(zipInputStream, "UTF-8")

                    var eventType = parser.eventType
                    var currentParagraph = StringBuilder()
                    
                    while (eventType != XmlPullParser.END_DOCUMENT) {
                        val name = parser.name
                        when (eventType) {
                            XmlPullParser.START_TAG -> {
                                if (name == "p") {
                                    currentParagraph = StringBuilder()
                                } else if (name == "t") {
                                    parser.next()
                                    if (parser.eventType == XmlPullParser.TEXT) {
                                        currentParagraph.append(parser.text)
                                    }
                                }
                            }
                            XmlPullParser.END_TAG -> {
                                if (name == "p") {
                                    val text = currentParagraph.toString().trim()
                                    if (text.isNotEmpty()) {
                                        paragraphs.add(text)
                                    }
                                }
                            }
                        }
                        eventType = parser.next()
                    }
                    break
                }
                entry = zipInputStream.nextEntry
            }
            zipInputStream.close()
        } catch (e: Exception) {
            Log.e(TAG, "Error parsing docx file", e)
        }

        return groupParagraphsToHymns(paragraphs)
    }

    private fun groupParagraphsToHymns(paragraphs: List<String>): List<ParsedHymn> {
        val hymns = mutableListOf<ParsedHymn>()
        var currentTitle = ""
        val currentVerses = mutableListOf<String>()

        for (para in paragraphs) {
            val trimmed = para.trim()
            if (trimmed.isEmpty()) continue

            // Determine if this paragraph represents a new hymn title.
            // A title usually starts with "Hymn" (e.g., "Hymn 1"), or starts with a digit ("1.", "1 "),
            // or is a short uppercase title.
            val isNewHymnTitle = trimmed.startsWith("Hymn", ignoreCase = true) ||
                    trimmed.matches(Regex("""^\d+[\s.:].*""")) ||
                    (trimmed.length < 60 && trimmed.matches(Regex("""^[A-Z0-9\s.,'’!?-]+$""")))

            if (isNewHymnTitle) {
                if (currentTitle.isNotEmpty() || currentVerses.isNotEmpty()) {
                    val title = if (currentTitle.isEmpty()) "Untitled Hymn" else currentTitle
                    val content = currentVerses.joinToString("\n\n")
                    hymns.add(ParsedHymn(title, content))
                    currentVerses.clear()
                }
                currentTitle = trimmed
            } else {
                if (currentTitle.isEmpty()) {
                    currentTitle = trimmed
                } else {
                    currentVerses.add(trimmed)
                }
            }
        }

        // Add the last hymn
        if (currentTitle.isNotEmpty() || currentVerses.isNotEmpty()) {
            val title = if (currentTitle.isEmpty()) "Untitled Hymn" else currentTitle
            val content = currentVerses.joinToString("\n\n")
            hymns.add(ParsedHymn(title, content))
        }

        return hymns
    }
}
