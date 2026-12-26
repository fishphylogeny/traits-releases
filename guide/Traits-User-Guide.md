# Traits 2026.1 User Guide

[Traits README](../README.md) · **User Guide** · [Getting Started](Traits-Getting-Started.md) · [Help](Traits-Help.md)

**Traits 2026.1 · Build 252** · [Raw NEXUS](reference/Raw-NEXUS-1.0.md) · [Project format](reference/Systematics-Project-1.0.md) · [Format history](reference/Version-History.md) · [Traits on GitHub](https://github.com/fishphylogeny/traits-releases)

**Contents**

- **[Workspaces](#workspaces)** — [Matrix](#matrix) · [Coding](#coding) · [Evidence](#evidence) · [Specimen](#specimen) · [DNA](#dna) · [Gallery](#gallery) · [Atlas](#atlas) · [Compare](#compare) · [Tree](#tree) · [History](#history)
- **[Menus, windows, and settings](#menus-windows-and-settings)** — [File](#file) · [Edit and View](#edit-and-view) · [Tree menu](#tree-menu) · [Matrix menu](#matrix-menu) · [Evidence menu](#evidence-menu) · [Analysis](#analysis) · [Fixed keyboard shortcuts](#quick-actions) · [Window and Help](#window-and-help) · [Settings](#settings)
- **[Basic use](#basic-use)** — [Add taxa in Matrix](#add-taxa-in-matrix) · [Define a character and code the taxa in Coding](#define-characters-and-document-observations) · [Open a tree without a matrix](#open-a-tree)
- **[Advanced use](#advanced-use)** — [Import a NEXUS matrix](#import-a-nexus-matrix) · [Document a score with a specimen](#document-a-score-with-a-specimen) · [Recode with a safety net](#recode-with-a-safety-net) · [Run a search](#run-a-search) · [Map characters on a tree](#map-characters-on-a-tree) · [Keep images usable when the project moves](#keep-images-usable-when-the-project-moves) · [Share a tree, a matrix, or a report](#share-the-selected-tree) · [Inside a project](#inside-a-project) · [Recover work](#recover-work) · [Citing built-in parsimony](#citing-built-in-parsimony)

---

Traits keeps a morphological matrix, the evidence for each score, specimens, DNA alignments, images, and trees in one project on the Mac.

A project is one `.sysproject` package, and [Inside a project](#inside-a-project) lists its files. Ten workspaces show the parts of the project. The menus and a few separate windows hold the commands that act on it.

This guide has four parts. Part 1 shows each workspace. Part 2 lists the menus, windows, and settings. Part 3 builds a small matrix, codes it, and opens a tree. Part 4 follows longer pathways. The screenshots show a copy of the bundled sample project, Icelinus Morphology.

![The Welcome window with three buttons.](images/welcome.png)

**Welcome.** Choose **Open Tree…**, **Open Matrix…**, or **New Matrix…**.

Choose **Help → Open Bundled Sample Project** for a fresh practice copy. Choose **File → Save** and select a folder for your own `.sysproject`. The bundled example stays unchanged. **Help → Getting Started** covers the basic steps, and **Help → Traits Help** answers common problems.

## Workspaces

The sidebar lists the ten workspaces above the taxa. Press ⌘1 through ⌘9 for the first nine and ⌘0 for History. The toolbar holds project commands, the Numeric or Written display switch, the lock, and **Search Taxa**. Scores can change only while the project shows **Unlocked**.

### Matrix

Matrix shows taxa in rows and characters in columns. The colored strip above the column numbers marks the partitions. Select a cell, a taxon, or a column number, and the inspector on the right follows the selection.

![Matrix with one cell selected and the score inspector on the right.](images/matrix-score.png)

**A selected score.** The inspector shows the current score, the character states, the evidence, the observation note, and the attached media.

<a name="choose-the-score-that-matches-the-observation"></a>

#### Ways to score a cell

| Method | What to do |
| --- | --- |
| Type | Select a cell and type a state number, `?`, or `-`. Tab moves to the next character. |
| Inspector | Click a state under **Character States**. |
| Score Observation | Press Space, or choose **Matrix → Choose Score…**. Type `(` or `{` in a cell to start a grouped score. |
| Matrix → Score Selected Matrix Cell | Press ⌃⌥⌘0 through ⌃⌥⌘9 for a state, ⌃⌥⌘U for missing, or ⌃⌥⌘X for inapplicable. |
| Several cells | Choose **Matrix → Fill Selected Taxa…** or **Matrix → Paste Rectangle…**. |
| Coding | Choose **Open in Coding** to score the taxon character by character. |

| Score | Meaning |
| --- | --- |
| `0` to `9` | A defined state |
| `?` | Missing data |
| `-` | Inapplicable |
| `(01)` | Polymorphic. Both states were observed. |
| `{01}` | Uncertain. Either state is possible. |

![The Score Observation sheet with Single, Polymorphic, and Uncertain tabs.](images/score-observation.png)

**Score Observation.** Choose **Single**, **Polymorphic (AND)**, or **Uncertain (OR)**, or type the score in the field.
![The Matrix menu.](images/menu-matrix.png)

**Matrix menu.** Every Matrix command is listed here. Part 2 describes each one.

**View → Character State Display** switches the cells between **Numeric** and **Written**.

![Matrix with state names in the cells.](images/matrix-written.png)

**Written display.** Each cell shows the state name.

#### The sidebar and the inspector

Click a taxon in the sidebar to select its row in every workspace. In Matrix, a selected taxon shows **Morphology Explorer** with **Rename Taxon…**, completeness, and review counts. A selected column shows **Character Explorer** with **Edit Character…**, the description, the type, the transformation, the weight, the partition, and a summary of the scores.

![Matrix with column 1 selected and Character Explorer in the inspector.](images/matrix-character.png)

**A selected character.** Character Explorer shows the definition, an image, and the matrix summary.

#### The observation and its history

Each score is an observation with its own record. Choose **Evidence → Open Full Observation** (⌘D) to open it. The Observation window holds the score, **Recorded By / Source**, a note, the evidence, and the media.

![The Observation window with the current score and the observation note.](images/observation.png)

**Observation.** Set the score here, including **OR · Uncertain** and **AND · Polymorphic** scores.
![The Observation window scrolled to Original Coding and Newest Change.](images/observation-history.png)

**Coding history.** The window records **First Coded**, **Last Changed**, **Original Coding**, and **Newest Change**.

**Scientific Revision History** lists every change to the score. **Revert Observation to This Revision…** restores an earlier one.

![Scientific Revision History with a Revert button under each revision.](images/observation-revisions.png)

**Revisions.** Each row shows the date and the change.

When you change a score that already has evidence, the inspector asks whether the evidence still applies. Choose **Keep Evidence** or **Change Evidence…**.

![The inspector asking whether the specimen still supports the revised score.](images/evidence-prompt.png)

**After a revision.** The new score is recorded. The prompt concerns the evidence only.

### Coding

Coding scores one taxon, character by character. Type a score in the box beside the state color and press Return. Traits applies the score and moves to the next character.

![Coding with a primary taxon, a comparison taxon, and ten characters.](images/coding.png)

**Coding.** Each row shows the character, its states, the current state, and the comparison state.

- **Primary Taxon** is the taxon you are scoring.
- **Comparison Taxon** adds a read-only column with a second taxon's scores.
- **Coding from** names the specimen, preparation, or literature source that supports the scores you enter next.
- **Characters** limits the list to all characters, unassigned characters, or one partition.

![The Coding from menu.](images/coding-from-menu.png)

**Coding from.** Choose an existing specimen or preparation, add a new one, or choose or add a literature source.

To add an image, click the image button at the left of a character row, or drop an image on it. Choose the file, then fill in the caption, the creator, and the rights. Traits links the image to the taxon, the character, the state, and the current **Coding from** source.

![The image details sheet for an observation image.](images/coding-image-sheet.png)

**Image details.** The top block shows the observation the image documents.

### Evidence

Evidence shows the source behind each score. A cell shows a specimen preparation, a literature source, or a dash when no evidence is recorded.

![Evidence with specimen and literature cells and Observation Details on the right.](images/evidence.png)

**Evidence.** Green cells cite specimens and blue cells cite literature. The bars at the bottom report coverage by partition.

- **Show** filters the grid to **All observations**, **Specimen**, **Literature**, **Multiple Sources**, **No Recorded Evidence**, or **Needs Review**. The filter menu beside it adds **Has Media**.
- **Add Evidence…** in Observation Details links an existing specimen or preparation, a new one, or a literature source.
- **Mark as Needs Review** (⌘R) flags a score. **Mark as Reviewed** clears the flag.
- The **Evidence** menu jumps to the next character without evidence, needing review, or missing a description.

![The Show menu.](images/evidence-show-menu.png)

**Show.** Six filters.
![The Add Evidence menu.](images/evidence-add-menu.png)

**Add Evidence…** Three sources.
![The Evidence legend.](images/evidence-legend.png)

**Legend…** The cell colors.

**Evidence → Fill Missing Sources…** writes one name into empty source fields. It fills the image creator and the observation recorder where they are blank and leaves existing sources, specimen evidence, and literature citations unchanged.

![The Fill Missing Sources sheet with two switches.](images/fill-missing-sources.png)

**Fill Missing Sources.** The sheet counts the empty fields before you commit.

### Specimen

Specimen lists catalog lots and their preparations under each taxon. The **Uses as Evidence** column counts the observations that cite each record.

![Specimen with catalog lots and preparations grouped by taxon.](images/specimen.png)

**Specimen.** Each catalog lot sits under its taxon, and each preparation sits under its lot.

- **+** adds a catalog lot to the selected taxon. The actions menu at the right of the search field adds a preparation.
- **Columns** shows or hides locality, coordinates, collector, date, counts, measurements, and notes.
- **Specimen Settings…** sets the recording mode, the default measurement type, the preparation types, and the GBIF options for the project.

#### Import specimens

Choose **Paste Specimen Text…** or **Open Specimen File…** from the import menu, or **File → Import → Specimens…**. Import Specimens shows each source line beside the catalog lot Traits proposes. Edit the destination, mark a row **Ignore**, then choose **Import Records**. **Cancel** leaves the project unchanged.

![The Import Specimens review sheet.](images/specimen-import.png)

**Import review.** The left list shows the status of each row. The right pane shows the original source and the proposed catalog lot.

#### GBIF Enhancer

GBIF Enhancer looks up the selected catalog lots in GBIF and proposes values for empty or differing fields. Select one or more catalog lots and choose **GBIF Enhancer…** from the actions menu. The lookup needs a network connection and starts when the window opens.

- Each lot shows the Traits record beside the GBIF match. Choose **Include** or **Skip** for each lot.
- Each field offers **Use GBIF**, **Keep Traits**, or **Leave Blank**.
- **Find GBIF Record…** searches by institution, collection, catalog number, and taxon when the automatic lookup finds no match.
- **Apply GBIF Enhancer** commits every accepted field as one change that Undo reverses.

### DNA

DNA holds several alignments in one project, one for each gene. The alignments are read-only and share the project's taxa. Choose **Import Alignment…** to add one, and choose the alignment to display from the **Alignment** menu.

![DNA showing the COI alignment.](images/dna-coi.png)

**COI.** The line under the title reports the alphabet, the taxa, and the sites.

![DNA showing the RAG1 alignment.](images/dna-rag1.png)

**RAG1.** A second gene in the same project.

**File → Import → Concatenate Alignments…** (⌥⌘J) exports the chosen alignments as one file in the order you set.

### Gallery

Gallery is the image library. It lists every image in the project and shows what each image is linked to.

![Gallery grouped by taxon with one image selected.](images/gallery.png)

**By taxon.** The inspector holds the assignment, the caption, the creator, the rights, and the storage.

![Gallery grouped by character.](images/gallery-character.png)

**By character.** The same images grouped by the character they document.

- **Taxon** and **Character** switch the grouping.
- **Import Media…** adds images. Assign each one to a taxon, a character, and a state in the inspector.
- **Export Portable Copy…** writes a copy of the project with every image embedded.
- **Delete Photo…** removes the selected image and its links from the project after you confirm. **Edit → Undo** restores it.

### Atlas

Atlas builds figure plates from Gallery images. Gallery stores and describes the images. Atlas arranges selected images into a lettered figure for publication and does not change the originals.

![Atlas with an outline, a four-panel figure, and Figure Properties.](images/atlas.png)

**Atlas.** The outline runs Atlas → Character → State → Image. The center page previews the figure.

- **New Atlas…** starts a figure from one taxon or from a set of characters.
- **Figure Properties** sets the size, the grid, the panel letters, and the material examined.
- **Export** writes the figure.

![The New Atlas sheet.](images/new-atlas.png)

**New Atlas.** Choose **Terminal** or **Character**, name the atlas, and select its images.

### Compare

Compare sets two datasets side by side and reports what differs. Use it to check what changed since an earlier version before you keep or undo the changes.

Dataset A starts as the current project. For Dataset B, choose another Traits project, a NEXUS or PHYLIP file, a Time Capsule, or an earlier historical state.

![The Dataset B menu with the Time Capsule submenu.](images/compare-menu.png)

**Dataset B.** A Time Capsule compares the project with a named earlier state.

![Compare Overview with three summary cards and a directional summary.](images/compare.png)

**Overview.** The cards report the relationship, the likely newer dataset, and the recommended working copy. The summary counts taxa and characters added, scores revised, and scores that became missing.

![The Differences tab listing two changed scores.](images/compare-differences.png)

**Differences.** Each row names the taxon, the character, and the score in each dataset.

![The Matrix tab with two highlighted difference cells.](images/compare-matrix.png)

**Matrix.** Select a highlighted cell to read both scores, their evidence, and their last revisions.

**Export** saves the comparison report. **Reverse Direction** swaps which dataset counts as earlier.

### Tree

Tree draws the trees stored in the project. Use the picker above the drawing to choose a tree, and the **Trees** menu to add, export, rename, or remove one.

![Tree showing a cladogram with support values.](images/tree-cladogram.png)

**Tree.** Choose **Cladogram** or **Phylogram**, then set the label style, **Zoom**, **Expansion**, and **Text Size**.

![Tree showing a phylogram with aligned labels and a scale bar.](images/tree-phylogram.png)

**Phylogram.** Branch lengths are drawn to scale. **Aligned** lines up the tip labels.

#### Reroot

Click a branch. The panel below the drawing names the branch and shows **Root Here** and **Rotate**. **Root Here** roots the tree on that branch. **Rotate** swaps the order of the descendants. **Branches → Original Root** returns to the source rooting.

![Tree with one branch selected and the Root Here and Rotate buttons.](images/tree-branch-selected.png)

**Select a branch.** The panel lists the characters that change on the branch.

![The same tree after rerooting.](images/tree-rerooted.png)

**After Root Here.** The status line reads **User-selected root**.

#### Collapse a basal split

Choose **Branches → Collapse Basal Split** to show a basal fork as part of the root. For example, if one side is Argentina and the other divides into Osmerus and a larger group, all three now meet at the root. The checkmark shows when the split is collapsed. Choose the command again to restore it.

If both sides branch, click the basal branch you want to collapse first. A root with three or more branches is already unresolved at that level. For a tree explicitly marked as rooted, use **Root Here** to choose a display root before collapsing.

The PDF follows the drawing. Traits hides the removed branch’s label and character optimization while the split is collapsed. The project, Newick, and NEXUS keep the resolved tree. Collapsing a split makes no judgment about its support.

#### Optimize

**Optimize** maps the morphological characters onto the displayed tree. Numbered hashes mark the characters that change on each branch. The arrow beside **Optimize** sets the method to **ACCTRAN**, **DELTRAN**, or **Unambiguous**.

![Tree with numbered hashes on the branches.](images/tree-optimization.png)

**Character optimization.** Each number is a character in the matrix.

The panel below the drawing reports the tree. The first line gives the drawing style and the rooting. The third line gives the number of characters, the weighted total, and the unweighted steps. With a branch selected, the panel lists each change on that branch with its states.

![The panel below the tree listing three character changes.](images/tree-optimization-panel.png)

**The bottom panel.** On this branch, characters 1, 4, and 9 change from state 1 to state 0.

![The Branches menu.](images/tree-branches-menu.png)

**Branches.** Order the branches, reroot, fit the tree, and show branch values or the overview.

### History

History lists three kinds of record. **Scientific Changes** logs each edit. **Daily Checkpoints** keep one saved state for each day you saved. **Time Capsules** are named states you create.

![History with a Time Capsule selected.](images/history.png)

**History.** Select a record to read its details.

Create a Time Capsule before a broad change, such as recoding a character or importing data. Give it a name and a note.

![The Create Time Capsule sheet.](images/create-time-capsule.png)

**Create Time Capsule…** Name the state you want to return to.

- **Restore Time Capsule…** returns the project to that state. Traits first saves a safety capsule of the current state, and one Undo reverses the restore.
- **Remove Time Capsule…** deletes the capsule and leaves the current project unchanged.
- Compare a Time Capsule with the current project in Compare before you restore it.

Each tool covers a different span of work. Undo covers the last few edits. The Observation window covers one score. A Time Capsule covers a milestone. Compare shows what changed between two states.

## Menus, windows, and settings

The Tree, Matrix, Evidence, and Analysis menus sit between View and Window.

### File

| Command | What it does |
| --- | --- |
| **New Project** (⌘N) | Starts a matrix with the taxon and character counts you enter. |
| **Open…** (⌘O) | Opens a project, a matrix, or a tree as its own document. |
| **Recover Projects…** | Lists recovery copies kept after an interruption. |
| **Save**, **Save As…**, **Revert to Saved…** | Save the project, save a copy, or discard edits since the last save. |
| **Import** | Adds trees, morphology, alignments, a tab-separated matrix, or specimens to the open project. |
| **Images and Project Copies** | Adds images, sets image storage, and exports project copies and image inventories. |
| **Export** | Writes trees, matrices, character lists, material examined, and reports. |
| **Consistency Checker…** | Reports unused states, constant characters, and taxa with all scores missing. |
| **Duplicate Character Checker…** | Reports characters with identical score patterns. |
| **Print…** (⌘P) | Prints the matrix or the tree. |

For uncertainty, choose NEXUS. TNT/NONA writes both uncertain and polymorphic scores in square brackets. When Traits reads that file, it treats both as polymorphic.

**File → Export** writes the matrix as Detailed NEXUS (Mesquite), Relaxed PHYLIP, TNT / NONA, aligned text, RTF, Markdown, or CSV. Each format offers the whole matrix, a taxon set, or the selected taxa.

![The Consistency Checker window.](images/consistency-checker.png)

**Consistency Checker.** Run it before you export.
![The Concatenate Alignments window with two alignments checked.](images/concatenate.png)

**Concatenate Alignments.** Check the alignments, set the order, and choose the format.

### Edit and View

| Command | What it does |
| --- | --- |
| **Edit → Undo**, **Redo** | Step through the edits in the current session. |
| **Edit → Find → Find Taxon…** (⌘F), **Find Character…** (⌥⌘F) | Locate a row or a column. **Show in Matrix** selects it. |
| The workspace names in **View** | Switch workspaces. |
| **View → Hide Sidebar** | Hides or shows the sidebar. |
| **View → Character State Display** | Switches the cells between **Numeric** and **Written**. |
| **View → Reset Taxon Column Width** | Returns the taxon column to its default width. |

![The Find Character sheet.](images/find-character.png)

**Find Character.** Search by number or by name.

### Tree menu

| Command | What it does |
| --- | --- |
| **Previous Tree**, **Next Tree** | Step through the trees in the project. |
| **Root on Selected Branch**, **Original Root** | Reroot the tree, or return to the source rooting. |
| **Collapse Basal Split** | Show or restore one basal fork in the drawing and PDF. |
| **Rotate Selected Node** | Swaps the order of the descendants. |
| **Ladderize** | Orders the branches **Larger First**, **Smaller First**, or in **Imported Order**. |
| **Fit Tree**, **Actual Size** | Set the zoom. |
| **Show Branch Values** | Shows support values and branch labels. |
| **Show Tree Overview** | Adds a small map of the whole tree. |
| **Show Character Optimization** | Shows or hides the numbered hashes. |

### Matrix menu

#### Add and remove

| Command | What it does |
| --- | --- |
| **Add Taxon** (⇧⌘T), **Add Character** (⇧⌘C) | Add one row or one column. |
| **Add Several…** (⌥⌘A) | Adds a number of taxa and characters at once. New cells begin as missing. |
| **Delete Selected Taxon or Character…** (⌘Delete) | Removes the selection. |
| **Move Selected Items Up or Left**, **Move Selected Items Down or Right** | Reorder rows or columns. |

Control-click a taxon name for **Add Taxon Above**, **Add Taxon Below**, and **Duplicate Taxon and Coding**. Control-click a column number for **Add Character Before**, **Add Character After**, and the partition and set commands.

![The Add Several sheet.](images/add-several.png)

**Add Several.** Set either count to zero to add only the other type.

#### Characters and states

| Command | What it does |
| --- | --- |
| **Character and Character State Worksheet…** (⌥⌘C) | Edits every character in one window. |
| **Open Selected Taxon or Character** | Opens one record in its own window. |

In the worksheet, select a character on the left, then edit its description, notes, transformation, and states on the right.

![The Character Worksheet with a character list and a state table.](images/character-worksheet.png)

**Character Worksheet.** The state table names each numbered state and shows whether the matrix uses it.

![The Character window.](images/character-details.png)

**Character window.** The name, the transformation, the type, the definition, and the states of one character.
![The Taxon window.](images/taxon-window.png)

**Taxon window.** The name, the rank, and the catalog lots of one taxon.

#### Merge and split

| Command | What it does |
| --- | --- |
| **Merge Characters or States…** | Combines two states of one character, or two characters. |
| **Split Character…** | Replaces one compound character with two or more characters. |
| **Split State…** | Divides one broad state and asks you to assign each affected observation. |

The merge preview counts the observations each state holds before and after. One Undo reverses the merge. Traits has no command that merges two taxa.

![The Merge Characters or States window on the States tab.](images/merge.png)

**Merge.** Choose the character, the state to merge, and the state that receives it.

In **Split Character…**, map every source state to a state in each destination and choose how each destination inherits evidence.

![The Split Character window.](images/split-character.png)

**Split Character.** Name each destination character and its states.

#### Sets and partitions

A set is a named selection of taxa or characters. Sets can overlap. A partition assigns each character to one group, and the colored strip in Matrix shows it.

| Command | What it does |
| --- | --- |
| **Character Sets…**, **Taxon Sets…** | Create and edit sets. Check the members and choose **Save Changes**. |
| **Character Partitions…** (⌥⌘P) | Creates partitions and assigns characters to them. |

![The Character Sets window with two members checked.](images/character-sets.png)

**Character Sets.** **Visibility** shows or hides the set in Matrix.

![The Character Partitions window with two partitions.](images/partitions.png)

**Character Partitions.** Select characters, then assign them to a partition.

#### Visibility and lock

| Command | What it does |
| --- | --- |
| **Hide Selected Taxa**, **Hide Selected Characters** | Remove rows or columns from view without changing the data. |
| **Show Hidden Content**, **Visibility History** | Bring them back. |
| **Lock Morphology** | Prevents edits to scores. |

### Evidence menu

| Command | What it does |
| --- | --- |
| **Add Evidence…** | Links a specimen, a preparation, or a literature source to the selected score. |
| **Manage Preparation Types…** | Edits the list of preparation types. |
| **Gallery** (⌥⌘G), **Import Media…** (⌥⌘M) | Open Gallery, or add images. |
| **Open Full Observation** (⌘D) | Opens the Observation window. |
| **Observation Provenance** | Shows the provenance of the selected score. |
| **Mark as Needs Review** (⌘R) | Flags the selected score. |
| **Fill Missing Sources…** | Fills empty source fields with one name. |
| **Next Problematic Character** (⌘J) | Jumps to the next character with a problem. |
| **Next Character Without Evidence** (⌃⌘E) | Jumps to the next score that cites no source. |
| **Next Character Needing Review** (⌃⌘R) | Jumps to the next flagged score. |
| **Next Character with Missing Description** (⌃⌘D) | Jumps to the next character with no description. |

Add ⇧ to each of the last three shortcuts to move to the previous character.

### Analysis

Analysis runs tree searches on the project data. Choose the programs first in **Settings → Analysis**.

| Command | What it does |
| --- | --- |
| **IQ-TREE Search…** | Runs a likelihood search on DNA, morphology, or both. |
| **PAUP\* Search…** | Runs a parsimony search in PAUP\*. |
| **Built-in Parsimony Search…** | Runs a quick parsimony search inside Traits on a small matrix. |
| **Analysis Runs** (⌃⌥⌘A) | Lists every run with its input, settings, and result. |

![The IQ-TREE Search sheet.](images/iqtree-search.png)

**IQ-TREE Search.** Choose the workflow, the data, and the alignment.
![The lower part of the IQ-TREE Search sheet.](images/iqtree-search-options.png)

**More options.** Add a second alignment or the morphology.
![The PAUP\* Search sheet.](images/paup-search.png)

**PAUP\* Search.** The sheet lists the included taxa, characters, and partitions.

To explore alternatives around the shortest tree found so far, turn on **Parsimony ratchet** and **Tree fusing**, then select **Revisit best tree**. Traits tries short searches after each group of four sequences and at the end. It temporarily changes some character weights and restores them before scoring trees for the result. These extra searches can take longer for a fixed number of sequences. Only independent sequences count toward **Stop after best recovered**.

![The Built-in Parsimony Search window before a run.](images/parsimony-search.png)

**Built-in Parsimony Search.** Choose the data and the search limits, then choose **Run**.
![The Built-in Parsimony Search window after a run.](images/parsimony-result.png)

**Result.** The window reports the best length and the trees retained.

A finished built-in search adds a strict consensus, a majority-rule consensus, and the numbered search trees to Tree. Save the project to keep them. For your methods section, see [Citing built-in parsimony](#citing-built-in-parsimony).

![The Analysis Runs window with one completed run.](images/analysis-runs.png)

**Analysis Runs.** Select a run to read its dataset, status, best tree length, and linked trees.

![Tree showing a strict consensus from the search.](images/tree-results.png)

**Result in Tree.** **View Analysis Run** opens the run that produced the selected tree.

<a name="quick-actions"></a>

### Fixed keyboard shortcuts

Use **View → Fixed Workspace Shortcuts** to switch workspaces. The scoring, evidence, and tree shortcuts appear in **Matrix**, **Evidence**, and **Tree**. Each one uses ⌃⌥⌘ with one key, which suits a Stream Deck or a keypad.

| Keys | Action |
| --- | --- |
| ⌃⌥⌘M, ⌃⌥⌘C, ⌃⌥⌘E, ⌃⌥⌘T | Open Matrix, Coding, Evidence, or Tree. |
| ⌃⌥⌘0 through ⌃⌥⌘9 | Score the selected cell with that state. |
| ⌃⌥⌘U, ⌃⌥⌘X | Score the selected cell as missing or inapplicable. |
| ⌃⌥⌘N | Move to the next unscored cell in the character. |
| ⌃⌥⌘V, ⌃⌥⌘B | Show the cell's evidence, or add evidence to the cell. |
| ⌃⌥⌘O | Show or hide character optimization. |
| ⌃⌥⌘F, ⌃⌥⌘R, ⌃⌥⌘L | Fit the tree, rotate the selected node, or ladderize smaller first. |
| ⌃⌥⌘P, ⌃⌥⌘G | Switch between phylogram and cladogram, or between natural and aligned labels. |

### Window and Help

| Command | What it does |
| --- | --- |
| **Window → New Window for Project** (⌥⌘N) | Opens a second window on the same project. |
| **Window → New Workspace Window** | Opens one workspace in its own window. |
| **Window → Welcome to Traits** | Shows the Welcome window. |
| **Help → Traits Help** (⌘?), **Getting Started**, **User Guide** | Open the three guides. |
| **Help → Open Bundled Sample Project** | Opens a fresh practice copy of the sample project. |
| **Help → Traits on GitHub** | Opens the downloads, version history, and guides in your browser. |

### Settings

Choose **Traits → Settings…**. Settings apply to the app on this Mac, and the project data stay unchanged.

#### General

General sets whether a project opens locked, the default state display, the default transformation for new characters, the warnings, and the default creator for new records.

![Settings, General.](images/settings-general.png)

**General.** Defaults for editing and for new records.

#### Appearance

Appearance sets **System**, **Light**, or **Dark**, the accent color, the taxon symbol, the character-state colors, and the evidence colors. The accent color marks selection and focus. State, evidence, partition, and DNA colors keep their meanings.

![Settings, Appearance.](images/settings-appearance.png)

**Appearance.** Ten accent colors and twelve terminal symbols.
![Settings, the state and evidence colors.](images/settings-colors.png)

**Colors.** One color for each state from 0 to 9.

![Matrix with the Orange accent.](images/theme-orange.png)

**Orange accent.** Selection and controls turn orange. The state colors stay the same.

![Matrix in Dark appearance.](images/theme-dark.png)

**Dark.** Matrix with the Teal accent.
![Tree in Dark appearance.](images/theme-dark-tree.png)

**Dark.** Tree with the Teal accent.

#### Workspaces & Toolbar

This pane shows, hides, and reorders the workspaces, and chooses the toolbar commands. **Restore Defaults** returns all ten workspaces.

![Settings, Workspaces and Toolbar.](images/settings-workspaces.png)

**Workspaces & Toolbar.** A hidden workspace keeps its data.

#### Tree settings

**Basal split** starts at **Resolved**. Choose **Collapsed** to collapse a single eligible fork automatically. A choice in **Branches** applies to the current tree and root in that window. Choose **Branches → Use Tree Default** to follow Settings again.

#### Media, Analysis, and Advanced

**Media** sets where new projects store images. **Analysis** turns on the built-in parsimony search and holds the paths to IQ-TREE and PAUP\*. Choose **Choose Executable…** for each program. **Advanced** copies the project storage diagnostics and reveals the crash reports.

![Settings, Media.](images/settings-media.png)

**Media.** Image storage for new projects.
![Settings, Analysis.](images/settings-analysis.png)

**Analysis.** Traits reports the version of each program it detects.
![Settings, Advanced.](images/settings-advanced.png)

**Advanced.** Diagnostics.

## Basic use

This part builds a small matrix, scores it in Coding, and opens a tree that has no matrix. The scores are practice values.

### Add taxa in Matrix

1. Choose **File → New Project** (⌘N). Enter the number of taxa and characters, then choose **Create**.
2. Select the first taxon and choose **Rename Taxon…** in the inspector. Type the name and choose **Save**. Repeat for each row.
3. Choose **Matrix → Add Taxon** (⇧⌘T) for each further taxon. Type the name and choose **Create**. Every score of a new taxon begins as missing.
4. Choose **File → Save** (⌘S) and name the project.

![The New Project sheet.](images/new-project.png)

**New Project.** Four taxa and ten characters.
![The New Taxon sheet.](images/basic-new-taxon.png)

**New Taxon.** Name the new taxon.

![A new matrix with every cell missing.](images/basic-new-matrix.png)

**The new matrix.** Every cell shows `?` until you score it.

<a name="define-characters-and-document-observations"></a>

### Define a character and code the taxa in Coding

1. In Matrix, select a cell in column 1 and press Space. Choose **Edit Character & States…**.
2. Type the character name and a name for each state, then choose **Save**.
3. Open **Coding** (⌘2) and choose the **Primary Taxon**.
4. Set **Coding from** to the specimen or publication you are reading. Skip this step if you have no source yet.
5. Type the score for character 1 and press Return. The label **Draft** shows until you press Return.
6. Continue down the list. Then choose the next **Primary Taxon**.
7. Set a **Comparison Taxon** to see a scored taxon beside the one you are coding.

![The Character window with a name and two states.](images/basic-character.png)

**The character.** Basihyal, with states absent and present.

![Coding with a typed score marked Draft.](images/basic-coding-draft.png)

**Draft.** The score is a draft until you press Return.

![Coding with a comparison taxon.](images/basic-coding.png)

**Comparison.** The comparison column shows the other taxon's state.

![Matrix with the first column scored.](images/basic-matrix-scored.png)

**Back in Matrix.** Column 1 holds the new scores.

<a name="open-a-tree"></a>

### Open a tree without a matrix

A tree file opens as its own project. No matrix is needed.

1. Choose **Open Tree…** in Welcome, or **File → Open…** (⌘O).
2. Select a Newick or NEXUS tree file. Traits opens it in **Tree** and makes one taxon for each tip.
3. Choose **Phylogram** to see branch lengths. Click a branch and choose **Root Here** to reroot.
4. Choose **File → Save** to keep the tree as a project. Add a matrix or an alignment later with **File → Import**.

![A tree file opened as a new project.](images/basic-tree-only.png)

**Tree only.** The tips become the taxa in the sidebar.

To add a tree to a project that already has a matrix, open **Tree** in that project and choose **Trees → Add Trees to Project…**. Traits matches the tip names to the taxa.

![An empty Tree workspace.](images/tree-empty.png)

**A project with no tree.** Use the **Trees** menu to add one.

## Advanced use

These pathways combine the workspaces. [Getting Started](Traits-Getting-Started.md) gives the basic steps for several of them.

### Import a NEXUS matrix

Use UTF-8 when possible. If Traits asks you to choose between Latin-1 and Mac Roman, compare the accented names with the original. Cancel if you cannot identify the encoding. Check for repeated taxon names before matching tips or exporting. A unique name helps other programs distinguish the records.

1. Choose **File → Open…** and select the NEXUS file. Traits opens it as a new document.
2. Read **Matrix Imported**. Check the taxa, the characters, and the partitions against the file.
3. Choose **File → Save As…** and save a `.sysproject`. Keep the NEXUS file as the source.
4. If the toolbar shows the project as locked, click the lock before you edit scores.

To add a matrix, an alignment, or trees to a project that is already open, choose **File → Import → Add Tree, Morphology or Sequence Files to Project…**.

### Document a score with a specimen

1. In **Specimen**, select the taxon and choose **+**. Enter the institution and the catalog number, then add each preparation you examined.
2. In **Coding**, set **Coding from** to that preparation and score the taxon.
3. For one score, select the cell in Matrix and choose **Add Evidence…** in the inspector.
4. Click the image button in Coding to attach an image of the structure.
5. Open **Evidence** and set **Show** to **No Recorded Evidence** to find the scores that still lack a source.

For a score taken from a publication, choose **Add Literature Source…** in place of a specimen.

### Recode with a safety net

1. In **History**, choose **Create Time Capsule…** and name it.
2. Make the changes. Use **Matrix → Merge Characters or States…** or **Split Character…** for structural changes.
3. In **Compare**, set Dataset B to the Time Capsule. Read **Differences**.
4. Keep the changes, or choose **Restore Time Capsule…** in History.

### Run a search

1. Choose **Traits → Settings… → Analysis** and choose the IQ-TREE or PAUP\* executable.
2. Choose **Analysis → IQ-TREE Search…**. Set **Analyze** to **DNA or combined data**.
3. For DNA with morphology, choose **Combine Sources and Review Taxa…**. Select the alignment, turn on **Include project morphology**, and review each taxon match.
4. To apply a partition scheme, choose **Choose NEXUS Partition File…**.
5. Choose **Run Search**. Follow the run in **Analysis → Analysis Runs**.
6. Add the result trees to **Tree**, then save the project.

#### Practice searches with the bundled example

For the COI alignment, choose the DNA workflow above and use IQ-TREE 3.1.4. ModelFinder may list **F81+ASC** and report **F81+F+ASC** for the fitted model. Both use the observed base frequencies here.

For morphology, choose the **iqtree2** executable for IQ-TREE 2.4.0 in **Traits → Settings… → Analysis** before opening the search window. This version is limited to a single unordered morphology search without branch support. Switch back to IQ-TREE 3.1.4 for DNA or combined searches. In this small example, versions 3.0.1 and 3.1.4 can stop while calculating marginal likelihood after the search. A printed score alone does not confirm a completed run.

1. Open the bundled sample. In **IQ-TREE Search…**, set **Workflow** to **Custom search** and **Analyze** to **Project morphology**. Choose one search and turn off **Estimate branch support**.
2. Select **Split by State Count**. This separates the two-state and three-state characters within each project partition for this run. The project and its scores stay unchanged.
3. Review the three groups. The first has characters 1–5, the second has 6, 8, 9, and 10, and the third has 7. File sites start at 1 in each file. Combined sites run from 1–5, 6–9, and 10 across the search input.
4. For this variable-character exercise, select **Variable-only sampling [+ASC]** for each group, then **Run Search**. Check **Analysis Runs** and save the project. In your research, use +ASC only if the sampling design excluded constant characters. A lack of observed constants alone does not establish that.

When the search finishes, select the completed run in **Analysis → Analysis Runs**. Choose **Add Trees to Project…** above the run files. For a pooled bootstrap run, choose the maximum-likelihood reference tree, the tree with support mapped to that reference, or the bootstrap consensus. Save the project after adding trees.

During a pooled search, Traits reports when IQ-TREE computes replicates, pools trees, maps support, and calculates the consensus. If IQ-TREE 3.1.4 stops with the known ascertainment error on the small morphological matrix, Traits keeps the log and skips unstarted searches. Review the settings and use 2.4.0 for the exercise.

For a quick parsimony check on a small matrix, turn on **Built-in Parsimony Search** in Settings and choose **Analysis → Built-in Parsimony Search…**.

### Map characters on a tree

1. Open **Tree** and choose the tree in the picker.
2. Click the branch that leads to the outgroup and choose **Root Here**.
3. Choose **Optimize**. Set the method with the arrow beside it.
4. Click a branch to read its character changes in the panel below the drawing.
5. Choose **File → Export → Tree → Export Tree PDF…** for a figure.

### Keep images usable when the project moves

**File → Images and Project Copies → Storage for Newly Added Media** sets where new images go.

| Storage | Where the image lives |
| --- | --- |
| **Embedded in Project** | Inside the `.sysproject` package |
| **Project Media Folder…** | In a managed folder outside the package |
| **Existing External Location** | In its original place, linked from the project |

- Before you share a project, choose **Export Portable Copy…** in Gallery or **File → Images and Project Copies → Export with Images Embedded…**.
- **Export without Images…** writes a copy with the images removed.
- **Consolidate Project Media…** and **Copy All Media to Project Media Folder…** gather scattered images.
- If an image is missing, select it in Gallery and choose **Locate Missing Image…**.
- **Show Project Storage Report…** lists where every image is stored.

<a name="share-the-selected-tree"></a>

### Share a tree, a matrix, or a report

| To share | Choose |
| --- | --- |
| One tree | **Trees → Export Selected Tree as Newick…** or **Export Selected Tree as NEXUS…** |
| A tree with its alignment for IQ-TREE | **Trees → Export IQ-TREE Alignment and Tree** |
| A tree figure | **File → Export → Tree → Export Tree PDF…** |
| A matrix for Mesquite, PAUP\*, or TNT | **File → Export → Detailed NEXUS (Mesquite)**, **Relaxed PHYLIP**, or **TNT / NONA** |
| A matrix for a manuscript | **File → Export → Matrix for Word Processor (.rtf)** or **Matrix as Markdown (.md)** |
| The character list | **File → Export → Characters** |
| Material examined | **File → Export → Specimens** |
| Completeness and review reports | **File → Export → Reports** |
| A figure plate | **Export** in Atlas |

Newick and NEXUS use the displayed rooting and retain the basal split even when the drawing collapses it. Choose **Branches → Original Root** first to export the source rooting.

### Inside a project

A `.sysproject` is a folder that Finder shows as one file. To see the files, make a copy of the project in Finder, Control-click the copy, and choose **Show Package Contents**.

| Path | Contents |
| --- | --- |
| `manifest.json` | The identity of the project, the revision of the last save, and the list of modules |
| `modules/com.fishphylogeny.traits/matrix.json` | The working data that Traits reads and writes, with the matrix, the DNA alignments, the trees, and the project state |
| `modules/com.fishphylogeny.traits/module.json` | The format version of the Traits data |
| `modules/com.fishphylogeny.traits/molecular-sources/` | The original bytes of each imported alignment, when present |
| `shared/taxa/`, `shared/taxonomy/`, `shared/references/`, `shared/provenance/` | One `index.json` each for the taxa, the taxonomy, the references, and the provenance |
| `shared/attachments/index.json` | The list of the images |
| `shared/attachments/data/` | The images stored in the project |
| `shared/matrix-history/index.json` | The matrix history, when present |
| `shared/analysis-runs/` | One folder for each built-in parsimony run stored in the project, with its settings, its result, and its retained trees |
| `raw NEXUS/FIND TRAITS DATA.txt` | A plain list of each dataset and the file that holds it |
| `raw NEXUS/v1/traits-morphology/` | The morphological matrix as a NEXUS file |
| `raw NEXUS/v1/traits-alignment/` | One NEXUS file for each DNA alignment |
| `raw NEXUS/v1/traits-tree/` | The trees as NEXUS files |
| `raw NEXUS/inventory.json` | Every NEXUS file with its checksum, and anything Traits could not write |

#### What a save does

- Traits assembles the complete package, validates it, and then replaces the saved project. A save that fails leaves the saved project intact.
- Each save writes the `raw NEXUS` folder again. Each `.nex` file has a `.json` file beside it that holds the stable identifiers and the meanings that NEXUS cannot express.
- A project last saved by an older version may lack the `raw NEXUS` folder until you save it again.

#### What stays outside

- Images in a **Project Media Folder** or an **Existing External Location** stay outside the package. So does an analysis run that uses **Store in Folder**.
- The `raw NEXUS` folder holds the matrix, the alignments, and the trees. The images, the evidence records, and the editing history remain in the other files.
- A project can hold 2 GiB of files, and one file can reach 512 MiB.

Traits does not read changes made inside the package, so edit copies. To open the NEXUS files without Traits, read [Recover the data without Traits](Traits-Help.md#recover-the-data-without-traits) in Traits Help. The [project format](reference/Systematics-Project-1.0.md) and [Raw NEXUS](reference/Raw-NEXUS-1.0.md) references describe every file.

### Recover work

| Situation | Choose |
| --- | --- |
| A recent edit was wrong | **Edit → Undo** (⌘Z) |
| One score needs its earlier value | **Revert Observation to This Revision…** in the Observation window |
| A set of changes was wrong | **Restore Time Capsule…** in History |
| You want the last saved state | **File → Revert to Saved…** |
| Traits quit unexpectedly | **File → Recover Projects…** |

For the package layout, read [Inside a project](#inside-a-project). When something goes wrong, read [Traits Help](Traits-Help.md).

When a built-in search ends, review its status and the trees retained. A canceled search can have a partial result. Save the project to keep the trees and run record together. Automatic recovery offers a fallback after an interruption.

### Citing built-in parsimony

Cite Traits and the methods you used. In **Traits → About Traits**, scroll to **Sources and Citations → Built-in Parsimony Search**. Select a title to open the source. Report the version, build, input data, search settings, and stopping condition for your run.

#### Character scoring

Traits uses Fitch’s method for unordered characters, including nucleotide sites. For ordered characters, it uses Sankoff’s dynamic programming with Wagner costs, one step per state interval.

- Fitch, W. M. 1971. [Toward defining the course of evolution: minimum change for a specific tree topology](https://doi.org/10.1093/sysbio/20.4.406). Systematic Zoology 20:406–416.
- Farris, J. S. 1970. [Methods for computing Wagner trees](https://doi.org/10.1093/sysbio/19.1.83). Systematic Zoology 19:83–92.
- Sankoff, D. 1975. [Minimal mutation trees of sequences](https://doi.org/10.1137/0128004). SIAM Journal on Applied Mathematics 28:35–42.

#### Starting trees and branch swapping

Traits adds taxa one at a time in random order, then searches by tree bisection and reconnection (TBR). Different starts can lead to different groups of short trees. The PAUP manual describes these procedures. Traits implements them independently.

- Maddison, D. R. 1991. [The discovery and importance of multiple islands of most-parsimonious trees](https://doi.org/10.1093/sysbio/40.3.315). Systematic Zoology 40:315–328.
- Swofford, D. L., and D. P. Begle. 1993. [PAUP: Phylogenetic Analysis Using Parsimony](https://www.phylo.org/tools/obsolete/Paup_Doc_31.pdf#page=59). Version 3.1, User’s Manual, pp. 37–42. Smithsonian Institution, Washington, D.C.

#### Optional searches

The parsimony ratchet temporarily changes character weights. Tree fusing exchanges subtrees with the same set of tips. Revisit best tree is Traits’ own schedule for extra ratchet and TBR searches after rounds of tree fusing.

- Nixon, K. C. 1999. [The parsimony ratchet, a new method for rapid parsimony analysis](https://doi.org/10.1111/j.1096-0031.1999.tb00277.x). Cladistics 15:407–414.
- Goloboff, P. A. 1999. [Analyzing large data sets in reasonable times: solutions for composite optima](https://doi.org/10.1111/j.1096-0031.1999.tb00278.x). Cladistics 15:415–428.

#### Consensus trees

The strict consensus keeps unrooted splits found in every retained tree (Sokal and Rohlf, 1981). Traits also reports a majority-rule consensus using splits in more than half of the retained trees. These frequencies do not measure bootstrap support.

- Sokal, R. R., and F. J. Rohlf. 1981. [Taxonomic congruence in the Leptopodomorpha re-examined](https://doi.org/10.1093/sysbio/30.3.309). Systematic Zoology 30:309–325.

---

[Traits README](../README.md) · **User Guide** · [Getting Started](Traits-Getting-Started.md) · [Help](Traits-Help.md) · [Back to top](#traits-20261-user-guide)
