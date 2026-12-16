# TECZ Hymnbook

An offline Android hymnal reader with a bundled collection of 178 Shona hymns. It has a collapsible sidebar, full-text search, favourites, adjustable fonts and themes, and an importer that can add hymns from a Word (`.docx`) file.

Built with Kotlin and Jetpack Compose (Material 3).

## Features

- **Hymn library:** 178 hymns bundled with the app, shown with their number, title, English tune name and key information.
- **Collapsible sidebar:** browse all hymns and jump straight to one.
- **Full-text search:** find a hymn by title or by any words in its text.
- **Favourites:** bookmark hymns and switch the list to favourites only.
- **Reading settings:** choose the font size and the font style (Serif, Sans or Monospace). Your choices are remembered.
- **Themes:** Red & Gold, Sepia Paper, Crisp Light and Dark.
- **Remembers where you were:** reopens on the last hymn you viewed.
- **`.docx` importer:** add hymns from a Word document. Each hymn's title and words are read out of the file.
- **Manage the library:** restore the default hymns or clear all hymns from within the app.
- **Works offline:** hymns are stored on the device in a local database, so no internet connection is needed.

## Requirements

- [Android Studio](https://developer.android.com/studio), recent enough to support Android Gradle Plugin 9.1
- JDK 17 or newer
- Android SDK 36
- A device or emulator running Android 7.0 (API 24) or newer

## Build and run

```bash
git clone https://github.com/mudirizabradshaw-glitch/ECZ-HYMNAL.git
cd ECZ-HYMNAL
```

**Android Studio:** open the folder, wait for Gradle to sync, choose a device or emulator, and click **Run**.

**Command line:**

```bash
./gradlew assembleDebug        # build a debug APK (on Windows: gradlew.bat assembleDebug)
./gradlew installDebug         # install it on a connected device or emulator
```

The debug APK is written to `app/build/outputs/apk/debug/`.

No API keys or extra setup are needed. The build looks for a `google-services.json` file but continues with a warning if it is missing. If you later add secrets, put them in a local `.env` file, which is excluded from git.

## Importing hymns from Word

1. Open the app's import option and pick a `.docx` file.
2. The app reads the paragraphs of the document and splits them into hymns, using each hymn's title line and the text that follows it.
3. Imported hymns are added to the library and appear in the sidebar and in search.

For best results, put each hymn's title on its own line, in the same style as the bundled hymns (for example `1. TITLE (64)`), followed by its verses. You can restore the original collection at any time from within the app.

## Project structure

```
app/src/main/
  assets/hymns.json          Bundled hymn collection (178 hymns)
  java/com/example/
    MainActivity.kt          App entry point
    ui/HymnApp.kt            Main screen: sidebar, search, reader, settings
    ui/theme/                Colours, typography and theme
    viewmodel/HymnViewModel.kt   App state: search, selection, favourites, settings, import
    data/                    Room database, DAO, repository, hymn entity, .docx parser
workspace/scratch/           Python scripts used to build hymns.json
```

## Tech stack

Kotlin, Jetpack Compose with Material 3, Room (local database), Moshi, Kotlin coroutines and Flow, and the KSP code generator. Tests use JUnit, Robolectric and Roborazzi.

## Testing

```bash
./gradlew testDebugUnitTest
```

## Licence and hymn texts

The source code is released under the [MIT License](LICENSE).

The licence applies to the code only. The hymn texts, tunes and any related material may be protected by copyright held by their authors, translators or publishers, and are not covered by the MIT License. Please make sure you have the right to share them before redistributing the hymns.
