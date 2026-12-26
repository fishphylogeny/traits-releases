# Getting Started

[Traits README](../README.md) · [User Guide](Traits-User-Guide.md) · **Getting Started** · [Help](Traits-Help.md)

**Traits 2026.1 · Build 252** · [Raw NEXUS](reference/Raw-NEXUS-1.0.md) · [Project format](reference/Systematics-Project-1.0.md) · [Format history](reference/Version-History.md) · [Traits on GitHub](https://github.com/fishphylogeny/traits-releases)

**On this page** · [Start](#start) · [Bring in data](#bring-in-data) · [Score and document](#score-and-document) · [Check and analyze](#check-and-analyze)

---

The steps most projects need, shown on the bundled sample project.

Choose **Help → Open Bundled Sample Project**. Traits opens a fresh practice copy of Icelinus Morphology with eight taxa, ten characters, two DNA alignments, six images, and one practice tree. Choose **File → Save** and select a folder to keep your own copy. The bundled example stays unchanged.

Each topic gives the steps and the fundamentals of one task. For every command, read the [User Guide](Traits-User-Guide.md). When something goes wrong, read [Traits Help](Traits-Help.md).

![The Welcome window with three buttons.](images/welcome.png)

**Welcome.** Choose **Open Tree…**, **Open Matrix…**, or **New Matrix…**.

## Start

### Quick start

The sidebar lists the ten workspaces above the taxa. The inspector on the right follows the selection. Scores can change only while the toolbar shows **Unlocked**.

1. To start an empty matrix, choose **New Matrix…** in Welcome or **File → New Project**. Enter the numbers of taxa and characters, choose **Create**, and save the project.
2. To use a practice matrix, choose **Help → Open Bundled Sample Project**.
3. To inspect a tree, choose **Open Tree…** in Welcome or **File → Open…** and select a Newick or NEXUS tree file. To open a matrix or a saved project, choose **Open Matrix…**.
4. In Matrix, select a taxon and choose **Rename Taxon…** in the inspector. Rename the existing rows.
5. Choose **Matrix → Character and Character State Worksheet…**. Name the existing characters and their states.
6. Select a cell and type a state number, or choose **Matrix → Choose Score…**. Type `?` for missing data and `-` for an inapplicable character.
7. Type `(` or `{` to start a group. `(01)` records both states. `{01}` records either state.
8. In Specimen, add catalog lots and preparations. In Evidence, link each score to the specimen, the publication, or the image that supports it.
9. Choose **File → Save**. Choose **File → Export → Detailed NEXUS (Mesquite) → Whole Matrix…** for an exchange copy.

![Matrix with one cell selected and the score inspector on the right.](images/matrix-score.png)

**A selected cell.** The inspector shows the score, the states, the evidence, and the media of the selected cell.

## Bring in data

### Importing data

| To bring in | Choose |
| --- | --- |
| A matrix as a new project | **File → Open…** |
| A tree as a new project | **Open Tree…** in Welcome, or **File → Open…** |
| A tree, a matrix, or an alignment into the open project | **File → Import → Add Tree, Morphology or Sequence Files to Project…**, or drop the files on the window |
| A DNA alignment | **Import Alignment…** in DNA |
| Specimens | **File → Import → Specimens…** |
| Images | **Evidence → Import Media…** (⌥⌘M) |

- Traits leaves the source file unchanged. Keep it.
- One Undo reverses an import into an open project.
- Save the result as a `.sysproject`.

### Importing NEXUS

To practice, open the sample project, choose **File → Export → Detailed NEXUS (Mesquite) → Whole Matrix…**, and open the file you exported.

1. Choose **File → Open…** and select the NEXUS file. Traits opens it as a new document.
2. Read **Matrix Imported**. It reports the format, the dimensions, and the counts of scored, missing, inapplicable, polymorphic, and uncertain scores.
3. Choose **Review Matrix**. Check the taxon names, the character names, the states, and the partitions against the file.
4. Choose **File → Save As…** and save a `.sysproject`.

![The Matrix Imported sheet.](images/import-sheet.png)

**Matrix Imported.** Read the import note before you choose **Review Matrix**.

<a name="nexus-fundamentals"></a>

#### Fundamentals in Matrix

- The colored strip above the column numbers marks the partitions.
- **View → Character State Display** switches the cells between **Numeric** and **Written**.
- **Edit → Find → Find Taxon…** (⌘F) and **Find Character…** (⌥⌘F) locate a row or a column.
- **Import Summary** in the status bar reopens the report until you close the project.

### Importing a tree

To practice, open **Tree** in the sample project, choose **Trees → Export Selected Tree as Newick…**, and open the file you exported.

1. Choose **Open Tree…** in Welcome. Traits opens the file in Tree and makes one taxon for each tip.
2. To add a tree to a project that has a matrix, open **Tree** and choose **Trees → Add Trees to Project…**. Traits matches the tip names to the taxa.
3. Choose **File → Save**.

![A tree file opened as a new project.](images/basic-tree-only.png)

**Tree only.** The tips become the taxa in the sidebar.

#### Fundamentals in Tree

- The picker above the drawing chooses the tree.
- **Cladogram** shows the branching. **Phylogram** draws the branch lengths to scale.
- Click a branch and choose **Root Here** to reroot. **Branches → Original Root** returns to the source rooting.
- **Branches → Show Branch Values** shows support values.
- Adding a tree does not require an unlocked matrix.

![Tree showing a cladogram with support values.](images/tree-cladogram.png)

**Tree.** Set the drawing style, the labels, **Zoom**, **Expansion**, and **Text Size**.

### Adding images

| To add | Choose |
| --- | --- |
| An image of one score | The image button at the left of a character row in Coding, or drop the image on it |
| Several images | **Evidence → Import Media…** (⌥⌘M), or **Import Media…** in Gallery |

1. Choose the file.
2. Enter the caption, the creator, and the rights.
3. In Gallery, assign the image to a taxon, a character, and a state in the inspector.

![The image details sheet for an observation image.](images/coding-image-sheet.png)

**Image details.** The top block shows the observation the image documents.

<a name="image-fundamentals"></a>

#### Fundamentals in Matrix

- Select a cell. The inspector lists the images attached to that score.
- Select a column number. **Character Explorer** shows the image of the character.
- **Evidence → Gallery** (⌥⌘G) opens every image in the project.

![Matrix with column 1 selected and Character Explorer in the inspector.](images/matrix-character.png)

**A selected character.** Character Explorer shows the definition and an image.

#### Image storage

**File → Images and Project Copies → Storage for Newly Added Media** sets where new images go.

| Storage | Where the image lives | Use it when |
| --- | --- | --- |
| **Embedded in Project** | Inside the `.sysproject` | The project must move or be shared as one file |
| **Project Media Folder…** | In a managed folder outside the project | The project holds many large photographs |
| **Existing External Location** | In its original place | The images are already organized on disk |

- Back up the `.sysproject` and every outside image folder.
- Before you share a project, choose **File → Images and Project Copies → Export with Images Embedded…**.
- **Show Project Storage Report…** lists where every image is stored.

### Specimen data

Specimen lists catalog lots and their preparations under each taxon.

1. Select the taxon and choose **+**. Enter the institution and the catalog number.
2. Add each preparation you examined from the actions menu beside the search field.
3. Choose **Columns** to show locality, coordinates, collector, date, counts, measurements, and notes.

![Specimen with catalog lots and preparations grouped by taxon.](images/specimen.png)

**Specimen.** **Uses as Evidence** counts the scores that cite each record.

#### Import a list

To preview a specimen table, choose **Paste Specimen Text…** in the Specimen import menu. Choose **Use Example TSV**, then **Preview**. Check the proposed matches and choose **Cancel** to leave the project unchanged. **TSV Instructions** describes the columns.

1. Choose **File → Import → Specimens…**, or **Paste Specimen Text…** or **Open Specimen File…** from the import menu in Specimen.
2. Read each source line beside the catalog lot Traits proposes. Edit the destination, or mark the row **Ignore**.
3. Decide every ambiguous taxon match yourself.
4. Choose **Import Records**. **Cancel** leaves the project unchanged.

![The Import Specimens review sheet.](images/specimen-import.png)

**Import review.** The original source is on the right beside the proposed catalog lot.

## Score and document

### Character coding

Coding scores one taxon, character by character.

1. In Matrix, select a column number and choose **Edit Character…**. Name the character and each state.
2. Open **Coding** (⌘2) and choose the **Primary Taxon**.
3. Set **Coding from** to the specimen, the preparation, or the publication you are reading.
4. Type the score and press Return. The label **Draft** shows until you press Return.
5. Continue down the list, then choose the next **Primary Taxon**.

![Coding with a primary taxon, a comparison taxon, and ten characters.](images/coding.png)

**Coding.** Each row shows the character, its states, the current state, and the comparison state.

#### Fundamentals in Coding

- **Comparison Taxon** adds a read-only column with a second taxon's scores.
- **Characters** limits the list to all characters, unassigned characters, or one partition.
- Each score you enter cites the current **Coding from** source.
- Coding accepts the defined states and can add only the next state in sequence.

![Coding with a typed score marked Draft.](images/basic-coding-draft.png)

**Draft.** Press Return to apply the score.

### Evidence

Evidence is the source behind a score. A source is a specimen preparation, a publication, or both.

1. Open **Evidence** and select a cell.
2. Choose **Add Evidence…** and link an existing specimen or preparation, a new one, or a literature source.
3. Set **Show** to **No Recorded Evidence** to find the scores that still lack a source.
4. Choose **Mark as Needs Review** (⌘R) for a score you doubt.

![Evidence with specimen and literature cells.](images/evidence.png)

**Evidence.** Green cells cite specimens and blue cells cite literature.

#### Fundamentals of evidence

- A dash marks a score with no recorded evidence.
- When you change a score that has evidence, Traits asks whether the evidence still applies. Choose **Keep Evidence** or **Change Evidence…**.
- **Evidence → Fill Missing Sources…** writes one name into the empty source fields and leaves existing sources unchanged.
- **Evidence → Next Character Without Evidence** (⌃⌘E) moves through the gaps.

![The inspector asking whether the specimen still supports the revised score.](images/evidence-prompt.png)

**After a revision.** The prompt concerns the evidence only.

### Rearranging matrix

Scores, evidence, and definitions travel with the row or the column you move.

1. Select a taxon in the sidebar or a column number in Matrix. Shift-click for a range. Command-click for separate items.
2. Drag the selection to the insertion line.
3. For one position at a time, choose **Matrix → Move Selected Items Up or Left** or **Move Selected Items Down or Right**.

- Press Escape during a drag to cancel it.
- One Undo reverses a move.
- **Matrix → Hide Selected Taxa** and **Hide Selected Characters** remove rows or columns from view without changing the data.

## Check and analyze

### Comparing datasets

Compare sets two datasets side by side and reports what differs.

1. Open **Compare**. Dataset A is the current project.
2. Set **Dataset B** to another Traits project, a NEXUS or PHYLIP file, a Time Capsule, or an earlier state.
3. Read **Overview** for the counts of taxa and characters added and scores revised.
4. Open **Differences** for each changed score, or **Matrix** to see the changed cells in place.

![Compare Overview with three summary cards.](images/compare.png)

**Overview.** The cards report the relationship, the likely newer dataset, and the recommended working copy.

![The Differences tab listing two changed scores.](images/compare-differences.png)

**Differences.** Each row names the taxon, the character, and the score in each dataset.

- **Reverse Direction** swaps which dataset counts as earlier.
- **Export** saves the comparison report.
- To practice, create a Time Capsule in History, change two scores, and compare the project with the capsule.

### Character optimization

Optimization maps the morphological characters onto the displayed tree.

1. Open **Tree** and choose the tree in the picker.
2. Click the branch that leads to the outgroup and choose **Root Here**.
3. Choose **Optimize**. The arrow beside it sets **ACCTRAN**, **DELTRAN**, or **Unambiguous**.
4. Click a branch. The panel below the drawing lists each change on that branch with its states.

![Tree with numbered hashes on the branches.](images/tree-optimization.png)

**Character optimization.** Each number is a character in the matrix.

![The panel below the tree listing three character changes.](images/tree-optimization-panel.png)

**The bottom panel.** On this branch, characters 1, 4, and 9 change from state 1 to state 0.

- The panel reports the number of characters, the weighted total, and the unweighted steps.
- A hash marks a change, and its number is the character.
- **File → Export → Tree → Export Tree PDF…** writes the figure.

### Phylogenetic analysis

Traits runs tree searches in IQ-TREE, in PAUP\*, or with its own parsimony search.

1. Choose **Traits → Settings… → Analysis**. Choose the IQ-TREE or PAUP\* executable, or turn on **Built-in Parsimony Search**.
2. Choose **Analysis → Built-in Parsimony Search…** for a quick search on a small matrix such as the sample. Choose **Run**.
3. For DNA or combined data, choose **Analysis → IQ-TREE Search…**. Choose **Combine Sources and Review Taxa…** to add the morphology.
4. Follow the run in **Analysis → Analysis Runs**.
5. Open **Tree** to see the result, then save the project.

![The Built-in Parsimony Search window after a run.](images/parsimony-result.png)

**Result.** The window reports the best length and the trees retained.

![The Analysis Runs window with one completed run.](images/analysis-runs.png)

**Analysis Runs.** Select a run to read its dataset, status, best tree length, and linked trees.

- A finished built-in search adds a strict consensus, a majority-rule consensus, and the numbered search trees to Tree.
- **Store in Project** keeps the inputs, the logs, and the trees of a run inside the project. **Store in Folder** puts each run in its own folder.

### Sharing your work

| To share | Choose |
| --- | --- |
| A matrix for Mesquite, PAUP\*, or TNT | **File → Export → Detailed NEXUS (Mesquite)**, **Relaxed PHYLIP**, or **TNT / NONA** |
| A matrix for a manuscript | **File → Export → Matrix for Word Processor (.rtf)** or **Matrix as Markdown (.md)** |
| One tree | **Trees → Export Selected Tree as Newick…** or **Export Selected Tree as NEXUS…** |
| A tree figure | **File → Export → Tree → Export Tree PDF…** |
| Material examined | **File → Export → Specimens** |
| A figure plate | **Export** in Atlas |
| The whole project with its images | **File → Images and Project Copies → Export with Images Embedded…** |

Run **File → Consistency Checker…** before you export a matrix.

---

[Traits README](../README.md) · [User Guide](Traits-User-Guide.md) · **Getting Started** · [Help](Traits-Help.md) · [Back to top](#getting-started)
