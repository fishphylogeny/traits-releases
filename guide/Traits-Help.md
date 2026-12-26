# Traits Help

[Traits README](../README.md) · [User Guide](Traits-User-Guide.md) · [Getting Started](Traits-Getting-Started.md) · **Help**

**Traits 2026.1 · Build 252** · [Raw NEXUS](reference/Raw-NEXUS-1.0.md) · [Project format](reference/Systematics-Project-1.0.md) · [Format history](reference/Version-History.md) · [Traits on GitHub](https://github.com/fishphylogeny/traits-releases)

**On this page** · [Scoring and editing](#scoring-and-editing) · [Going back](#going-back) · [Saving, images, and sharing](#saving-images-and-sharing) · [Inside a project](#inside-a-project) · [Importing, trees, and searches](#importing-trees-and-searches) · [Reporting a problem](#reporting-a-problem)

---

Find the problem, then follow the steps.

Each answer names the commands as they appear in Traits. To learn the basic steps, read [Getting Started](Traits-Getting-Started.md). For every workspace and menu, read the [User Guide](Traits-User-Guide.md).

To try an answer safely, choose **Help → Open Bundled Sample Project**. Traits opens a fresh practice copy each time.

## Scoring and editing

### I can't change a score

The matrix is locked. The toolbar shows **Locked**.

1. Click the lock in the toolbar, or choose **Matrix → Unlock Morphology**.
2. Select the cell and score it.

**Traits → Settings… → General → Matrix editing when opened** sets whether projects open locked.

![Settings, General.](images/settings-general.png)

**Matrix editing when opened.** Choose **Locked** or **Unlocked**.

### Typing a number does nothing

1. Check that the toolbar shows **Unlocked**.
2. Click a cell in Matrix so the grid has the keyboard.
3. Choose **View → Character State Display → Numeric**. A cell accepts one key, a state number, `?`, or `-`.

In Written display, select the cell and choose **Matrix → Choose Score…**. Cells in DNA and Evidence do not accept typed scores.

### Coding will not accept a state number

Coding accepts the states the character defines. It can add only the next state in sequence, so a character with states 0 and 1 accepts 2 and refuses 4. Read the status message under the row. To name the states first, select the character in Matrix and choose **Edit Character…**.

### A taxon or a character is missing from Matrix

It is hidden. Choose **Matrix → Show Hidden Content** or **Matrix → Visibility History**. A character set can also hide its members. Check **Visibility** in **Matrix → Character Sets…**.

### I moved a row or a column by accident

Choose **Edit → Undo** (⌘Z). Traits records a move as one change. Scores, evidence, and definitions travel with the row or the column.

## Going back

### I made changes and I want the earlier version

Save what you have first. Then compare before you restore.

1. Choose **File → Save As…** and save a copy under a new name. Keep a backup of the original `.sysproject`.
2. Open **History**. Find a Time Capsule or a Daily Checkpoint from before the changes.
3. Open **Compare**. Set **Dataset B** to that Time Capsule or earlier state.
4. Read **Differences**. Each row names the taxon, the character, and both scores.
5. To return the whole project, choose **Restore Time Capsule…** in History. The project must be unlocked.

Traits saves a safety capsule of the current state before it restores, and one Undo reverses the restore.

![History with a Time Capsule selected.](images/history.png)

**History.** Select a record to read its details.

![The Dataset B menu with the Time Capsule submenu.](images/compare-menu.png)

**Dataset B.** Choose the earlier state.

![The Differences tab listing two changed scores.](images/compare-differences.png)

**Differences.** The scores that differ.

### I want one score back

1. Select the cell and choose **Evidence → Open Full Observation** (⌘D).
2. Scroll to **Scientific Revision History**.
3. Choose **Revert Observation to This Revision…** under the revision you want.

![Scientific Revision History with a Revert button under each revision.](images/observation-revisions.png)

**Revisions.** Each row shows the date and the change.

### Which command takes me back

| Situation | Choose |
| --- | --- |
| The last edit was wrong | **Edit → Undo** (⌘Z) |
| One score needs its earlier value | **Revert Observation to This Revision…** in the Observation window |
| A set of changes was wrong | **Restore Time Capsule…** in History |
| You want the last saved state | **File → Revert to Saved…** |
| Traits quit unexpectedly | **File → Recover Projects…** |

Undo and Redo last until the project closes. Time Capsules and Daily Checkpoints stay in the saved project.

### Traits quit before I saved

1. Choose **File → Recover Projects…**.
2. Choose **Open** on the row you need. The recovery opens as an unsaved document.
3. Choose **File → Save**.

**Discard** removes one recovery copy. Closing the window leaves the copies in place.

### I am about to make a large change

1. Open **History** and choose **Create Time Capsule…**. Give it a name and a note.
2. Choose **File → Save As…** for a dated copy.
3. Back up the `.sysproject`, and the image folder if the images sit outside the project.

![The Create Time Capsule sheet.](images/create-time-capsule.png)

**Create Time Capsule…** Name the state you want to return to.

## Saving, images, and sharing

### Traits will not save

1. Choose **File → Save As…** and pick a folder you can write to.
2. If **Allow Traits to Save This Project** appears, choose the folder that holds the project.

If you cancel the save panel while closing, Traits keeps the project open.

### An image is missing

| Where the image was stored | Choose |
| --- | --- |
| A Project Media Folder that moved | **File → Images and Project Copies → Relocate Project Media Folder…** |
| Its original place on disk | Select the image in Gallery and choose **Locate Missing Image…** |

After you locate one image, Traits offers to find the others in the same folder.

### My collaborator cannot see the images

The images sit outside the project. Choose **File → Images and Project Copies → Export with Images Embedded…**, or **Export Portable Copy…** in Gallery, and send that copy.

## Inside a project

### Recover the data without Traits

A `.sysproject` is a folder that Finder shows as one file. Each time Traits saves, it writes the matrix, the alignments, and the trees as NEXUS files in the `raw NEXUS` folder of the project.

1. In Finder, make a copy of the project.
2. Control-click the copy and choose **Show Package Contents**.
3. Open `raw NEXUS/FIND TRAITS DATA.txt`. It lists each dataset and the file that holds it.
4. Copy the `.nex` file and its `.json` file out of the package.
5. Open the `.nex` file in a text editor or in a program that reads NEXUS.

| To recover | Look in |
| --- | --- |
| The morphological matrix | `raw NEXUS/v1/traits-morphology/` |
| A DNA alignment | `raw NEXUS/v1/traits-alignment/` |
| The trees | `raw NEXUS/v1/traits-tree/` |
| The images stored in the project | `shared/attachments/data/` |

- Each NEXUS file is an export of the last save.
- A project last saved by an older version may lack the `raw NEXUS` folder until you save it again.
- Traits does not read changes made inside the package, so edit the copies.

For every file in a project, read [Inside a project](Traits-User-Guide.md#inside-a-project) in the User Guide.

## Importing, trees, and searches

### An import added duplicate taxa

Traits looks for an exact name first. When adding data to a project, it can match underscores with spaces if the match is unique. Check capitalization, punctuation, and accents. If the two rows represent the same taxon, undo the import, correct the name, and import again.

### An alignment will not import

Traits reports sequences of unequal length. Check the dimensions and the interleaving in the source file.

### A large import seems to have stopped

Wait for the **Importing** indicator to finish. The rest of the app stays responsive during an import.

### The tree shows no character changes

| Cause | Choose |
| --- | --- |
| Optimization is off | **Optimize** |
| The project was reopened | **Optimize** again. Traits reconstructs the changes each session. |
| The basal split is collapsed | **Branches → Collapse Basal Split** to turn it off |
| The branch has zero length in a phylogram | **Cladogram** |

### Traits cannot find IQ-TREE or PAUP\*

Choose **Traits → Settings… → Analysis**, then **Choose Executable…** beside the program. For IQ-TREE 3, first copy the entire extracted IQ-TREE folder into **Applications** in Finder. In Traits, choose `iqtree3` from the **bin** folder in that copy. Check for **Detected IQ-TREE** and its version. For a search with no outside program, turn on **Built-in Parsimony Search**.

![Settings, Analysis.](images/settings-analysis.png)

**Analysis.** Traits reports the version of each program it detects.

### The sample morphology search will not run

Use IQ-TREE 3.1.4 for COI. For the sample morphological matrix, choose IQ-TREE 2.4.0, **Custom search**, **Project morphology**, one search without branch support, and **Split by State Count**. Check the three groups before selecting **Variable-only sampling [+ASC]** for this practice search. Follow the [sample search steps](Traits-User-Guide.md#run-a-search). A score printed before an engine error does not confirm a completed search.

To bring a completed result into Tree, select the run in **Analysis → Analysis Runs** and choose **Add Trees to Project…** above the run files.

### A saved run has lost its files

Choose **Analysis → Analysis Runs**, select the run, and choose **Locate Folder…**. Select the folder that contains `run.json`, then save the project.

## Reporting a problem

### What to include

Send the report to traits.application@gmail.com.

- The Traits version and build from **Traits → About Traits**
- The file type you opened or imported
- The exact steps, in order
- A screenshot

Please do not send videos.

**Traits → Settings… → Advanced** offers **Copy Project Storage Diagnostics** and **Reveal Crash Reports…**. The diagnostics report counts and sizes and leaves out your data.

---

[Traits README](../README.md) · [User Guide](Traits-User-Guide.md) · [Getting Started](Traits-Getting-Started.md) · **Help** · [Back to top](#traits-help)
