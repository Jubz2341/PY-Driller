# Source Code Evolution Analyzer (PY-Driller)

A collaborative software engineering research project that helps developers understand how source files change between versions. It maps corresponding lines, highlights edits, identifies potential bug fixes and estimates where defects may have first appeared.

## What it does

- Maps old and new source lines, including moved, renamed, inserted, deleted and split lines.
- Uses structured matching and similarity heuristics to analyze code evolution.
- Flags likely bug fixes and traces potential origins through file-version history.
- Presents line mappings in a side-by-side comparison interface.

## Evaluation

The team evaluated the line-mapping approach on 25 manually annotated file pairs. The project report states that 23 of 25 pairs achieved perfect precision, recall and F1 scores on that dataset. These results describe the collected test cases, not guaranteed accuracy on unseen code. Bug detection and origin estimates are heuristic.

## Explore the project

- [Source code](code/)
- [Test data](code/data/)
- [Line-mapping implementation](code/lh_diff/)
- [Bug identification](code/bug_identifier_commented.py)
- [Test script](code/main_test_commented.py)
- [Results](code/results/)
- [Full project report](code/Project%20Report.docx)

This is a team research project; the detailed report below preserves the original technical discussion and attribution.

---

# PY-Driller
A Language Independent Approach for Line Mapping and Bug Tracking 

Amir Hossein Danesh
faculty of science
University of Windsor 
Windsor, Canada
danesh@uwindsor.ca

Devam Mekhia
faculty of science
University of Windsor
Windsor, Canada
mekhia@uwindsor.ca

Mohammad Al-Jarousha
faculty of science
University of Windsor 
Windsor, Canada
aljaroum@uwindsor.ca 

Oghenedore Jubilee Anikori
faculty of science
University of Windsor
Windsor, Canada
anikori@uwindsor.ca

Mayar Alkhatib
faculty of science
University of Windsor 
Windsor, Canada
alkhati4@uwindsor.ca


Abstract— This report presents a language independent line mapping tool for tracking changes between versions of source code files. It detects inserted, removed, and modified lines, estimates which changes are likely bug fixes, and uses version history to infer where buggy codes were introduced. The version timeline traces reverse from each suspected bug fix. The tool produces line levels reports and summary statistics to help understand code evolution and bug history.
Keywords— Software evolution, line mapping, bug fix detection, bug introduction, source code differencing.

I.	INTRODUCTION
The modern software system has evolve through the frequent changes in their source code files. Each changes alters one or more individual lines. Understanding how each lines changes across versions is important for different tasks such as debbing, maintenance and code review. LH-diff tools highlight the added and removed line but they don’t explicitly track how a specfic line in the old version maps to one or more in the new version.
In this project, we implemented a language independent line mapping tool based on LHDiff and applied it to pairs of different file versions. Our tool generates a mapping between the old and new version lines and identifies which lines were added and removed. We evaluate our approach using 25 pairs of files with manually collected line mappings. 


	The key results of our work includes a working implementation that generates line mappings for pairs of versions, a bug fix detector that can highight lines that are likely to be bug related. Overall, our tool correctly identifies line mappings in out collected dataset and provides reports for both line mapping and bug history.

II.	DATA COLLECTION

To evaluate the performance of the technique, the program was tested on a dataset consisting of 25 pairs of source files with close to 600 manually verified line mappings in total. Each dataset pair represents a different type of code evolution scenario, including simple edits, variable renames, method reordering, logic rewrites, and line splitting. Each old file was matched against its corresponding new file using the complete seven pass matching pipeline along with conflict resolution, reorder detection, and split detection. The resulting predicted mappings were then directly compared to the manually verified ground truth mappings in order to compute precision, recall, and F1 score values for each test case.
The evaluation results show extremely high performance across nearly all datasets. Out of the 25 test cases, 23 achieved perfect precision, recall, and F1 scores of 1.0, meaning that every predicted mapping was correct and every correct mapping was successfully identified. TC02 achieved a precision and recall of approximately 0.962, with an F1 score of approximately 0.962 as well. TC08 achieved a precision of 0.95 and a recall of 1.0, resulting in an F1 score of approximately 0.974. All remaining test cases achieved perfect scores across all three metrics. When aggregated across the entire dataset of close to 700 line mappings, the system achieved near perfect overall accuracy with only a very small number of mismatches across all test cases.

III.	TECHNIQUE DESCRIPTION AND EVALUATION

	The line mapping technique implemented in the lhdiff program is designed to robustly match lines between two versions of source code even when the code has undergone significant structural, semantic, or formatting changes. Instead of relying only on raw text comparison, the technique combines textual similarity, contextual similarity, structural analysis, control flow analysis, semantic pattern detection, and variable rename detection. The overall goal of the method is to correctly map old lines to their most likely corresponding new lines even in the presence of refactoring, reordering, and logic rewrites. This multi layer approach allows the system to handle both simple edits such as direct line changes and complex edits such as moved methods, renamed variables, and rewritten logic.
Before any actual line to line matching occurs, the system performs a structural analysis pass over both the old and new files. During this stage, the program identifies method boundaries by scanning for method declarations and tracking opening and closing braces. This allows each line to be associated with a specific method context rather than treating the entire file as one flat structure. The system also detects removed fields by extracting Java style field declarations and checking which fields exist in the old version but not in the new version. If a field is removed, the program then analyzes how that field was used in the old code and searches for likely replacement patterns in the new code using heuristic confidence scoring and predefined semantic patterns. In parallel with this, the program builds detailed variable usage profiles for both versions of the file. These profiles include how often a variable is used, which methods it appears in, what operations are applied to it, and what surrounding context exists near each usage. These profiles are later used to detect variable renaming.
Once the structural information is available, the system performs variable rename detection using a four stage process. First, it attempts to match variables using contextual similarity based on shared method usage, shared operations, and shared normalized surrounding code. Second, it applies pattern based rules that detect common renaming conventions such as suffix changes or binding to type transformations. Third, it applies a semantic similarity stage that combines Levenshtein string distance with contextual similarity to score rename candidates. Fourth, it analyzes paired renames where multiple related variables appear to be renamed together in a consistent pattern. All potential renames are then validated to ensure that the old name no longer appears in the new version and that the operational behavior of the variable remains consistent. The result of this stage is a validated rename map that allows later matching steps to compare adjusted versions of lines when needed.
After preprocessing and structural detection are complete, the core matching algorithm executes in seven ordered passes. In the first pass, the system assigns exact matches by selecting line pairs that exceed a very high similarity threshold. These typically correspond to unchanged lines. In the second pass, the system applies enhanced structural matching using the detected field replacements, semantic equivalences, and logic rewrite information. For example, if a field was removed and replaced by a new access pattern, the system boosts the similarity score for those replacement lines even if the raw text similarity is low. In the third pass, the system specifically targets control flow lines such as if, for, while, and return statements since these often move or change during refactoring. These lines are matched using both similarity and positional adjustments. In the fourth pass, the algorithm performs a local neighborhood search where it attempts to match lines within a small window around their original location, which is effective for minor edits and small reorderings. In the fifth pass, any remaining structural matches that were not caught earlier are resolved using the field replacement confidence scores. In the sixth pass, the system performs a global search across all remaining candidate lines and selects the best available match that exceeds a minimum similarity threshold. Finally, in the seventh pass, the system applies a forced matching step where even low confidence matches are assigned if no better alternative exists. This ensures that the maximum possible number of old lines receive a match. After all seven passes, conflict resolution is applied in cases where multiple old lines map to the same new line. In such cases, the system retains the highest confidence mapping and attempts to relocate the others to nearby valid alternatives using semantic filtering.
To handle structural edits where a single old line is split into multiple new lines, the system applies a dedicated line splitting detection phase. This process checks whether combining adjacent new lines produces a higher similarity score than any individual line. It uses multiple validation checks including combined similarity, token overlap, and relative improvement over the best individual match. If these conditions are met, the system records the mapping as a one to many relationship rather than a simple one to one mapping. This allows the tool to accurately represent formatting and decomposition changes. In addition, the system includes a reorder detection phase that targets unmatched lines that may have been moved to different methods or different locations within the same method. This phase expands the search window dynamically based on method context and uses both raw similarity and rename adjusted similarity to identify moved lines.
The majority of correct mappings were resolved during the early stages of the matching pipeline, particularly during the exact match pass and the enhanced structural matching pass. The exact match pass handled unchanged and lightly edited lines with extremely high confidence. The enhanced structural, control flow, and semantic pattern passes accounted for most of the remaining successful matches by correctly resolving renamed variables, rewritten logic, and field refactorings. Later passes such as the local search, global search, reorder detection, and forced matching stages primarily contributed to resolving edge cases involving reordered lines, extracted helper methods, and formatting driven line splits.
The few mismatches that did occur were concentrated in the most structurally complex scenarios, particularly in files containing aggressive refactoring where large blocks of logic were extracted into separate helper methods with minimal lexical overlap. In these cases, both textual similarity and contextual similarity can become weak, which increases ambiguity even when reorder detection is enabled. A small number of ambiguous matches also occurred where multiple control flow statements had very similar structure within the same method. Despite this, the system generally still produced a reasonable approximate mapping rather than failing to produce a match at all.

IV.	PRESENTATION OF LINE MAPPING INFORMATION
The LHDiff program computes the line-mapping information on the backend, and the website visualizes these results through a side-by-side diff view that displays the old and new files in two parallel, labeled panels (see Figure 1). Each line in the old file is aligned with its corresponding line in the new file, allowing users and developers to clearly interpret how the datasets relate. A dedicated API layer translates the raw mapping output into visualization-ready data without altering the underlying matching results. In this stage, each old line is examined to determine its status: if it has no match, it is labeled as deleted; if it maps to a new line with identical content, it is labeled as unchanged; and if it maps to a new line with different content, it is labeled as changed. Simultaneously, the API tracks which new lines were matched and marks any unmapped new lines as inserted. These status labels are then passed to the frontend, where the interface color-codes each line pair based on the type of change detected by LHDiff—green for unchanged, yellow for partially modified, red for deleted, and blue for inserted. When a line is fully replaced, the old line appears in red and the corresponding new line appears in blue. This visualization makes structural differences immediately clear, and a legend in the sidebar provides a concise summary of the color scheme to support intuitive interpretation of the line mappings.
 Fig. 1: An example of files being compared in the visual utility
V.	IMPLEMENTATION OF BUG IDENTIFIER
In addition to detecting line mappings, we created a method to identify bug fixes across multiple versions of source files. This method is based on the assumption that a bug fix appearing in a later version corresponds to defective code that existed in an earlier version. By combining semantic analysis with historical line tracing, the system is able to both classify likely fixes and estimate where each bug was first introduced in the version history.
The process begins with automatic version discovery and timeline construction. File names are scanned using flexible pattern matching to extract version numbers from common naming conventions such as _v2, version3, or old_1. Files that share the same base name are grouped together and sorted numerically to form a chronological evolution timeline. This allows the system to track how a single source file changes over time without requiring manual version labeling.
When two versions are selected for comparison, the system computes line level changes using normalized line content and previously established line mappings when available. From these mappings, the system identifies modified lines and newly inserted lines that represent meaningful code evolution between the two versions.
Each detected change is then passed through a semantic analysis engine designed to estimate whether the modification represents a bug fix. This engine compares the old and new versions of each line using structured patterns for defensive programming, validation, error handling, null checking, bounds checking, and logic correction. The analysis relies on both regular expression matching and keyword based heuristics to detect the introduction of protective constructs such as try-catch blocks, input validation checks, and exception handling logic.
Each semantic category contributes a weighted confidence score to the final classification. For example, the introduction of explicit error handling and null protection carries higher weight than simple logic flow changes. The individual category scores are combined into a unified bug fix score that represents the likelihood that the observed change corrected a defect. Additional weighting is applied when bug related comments or fix annotations appear in the code, and when unsafe behavior transitions into guarded behavior.
After scoring, the system filters the changed lines using threshold based selection to identify potential bug fixes. Lines that show strong evidence of validation, defensive programming, null checks, or error handling are retained as likely fixes. For each retained change, the system records both the textual modification and the semantic reasoning that contributed to the classification.
To determine where each bug was originally introduced, the system applies a recursive blame process across the file version timeline. For a given buggy line, the system attempts to map it backward into previous versions using the same line matching framework that was used for change detection. If a high confidence match is found in a prior version, the process continues recursively until the earliest confident occurrence is identified. If no strong match is found, the current version is assigned as the probable introduction point with reduced confidence.
The tracing process uses a hybrid similarity strategy. It first attempts normalized line matching between versions. If this fails, it falls back to lexical overlap analysis based on shared token similarity. This allows the system to remain robust when code has been partially rewritten or reformatted across versions while preserving its underlying behavior.
For full datasets, the system automatically analyzes every consecutive version pair within each file group. It detects all potential bug fixes between versions, traces the historical origin of each bug, and aggregates the results into a structured timeline that includes fix locations, introduction estimates, and confidence values. A validation stage then flags cases with insufficient version history or low confidence bug origins to highlight uncertainty in the tracing results. The same functionality is also exposed through a pairwise interface that operates directly on a single old and new file version. In this mode, the system returns all detected changed lines, the subset classified as potential bug fixes, and the estimated origin of each bug using the surrounding version history.

VI.	CONCLUSION

	This project presented the design and implementation of a language independent line mapping and bug analysis tool based on the LHDiff framework. The system successfully maps lines between different versions of source code, detects inserted, removed, and modified lines, and applies semantic analysis to identify changes that are likely related to bug fixes. By leveraging version history, the tool is also able to estimate where bugs were originally introduced with an associated confidence level.
The experimental results showed that the line mapping technique achieved near perfect accuracy across a diverse dataset of file versions, demonstrating its robustness under both simple edits and complex refactoring scenarios. The bug detection component further extends the usefulness of the tool by providing insight into how defects evolve and are resolved over time.
Overall, this project demonstrates that combining structural analysis, semantic reasoning, and historical tracing is an effective approach for understanding software evolution at the line level. The tool can support developers in tasks such as debugging, maintenance, and code review by providing clear visibility into how code changes and how bugs propagate through versions.
