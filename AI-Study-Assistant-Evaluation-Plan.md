## 1. Evaluation Objective

The purpose of this evaluation is to determine whether the AI Study Assistant generates relevant, useful and accurate summaries from student-provided study materials.

The current Figma prototype demonstrates the intended user experience using predefined study materials and sample summaries. It does not currently support user-provided inputs or real-time AI-generated summaries.

This evaluation plan is designed for the future functional version of the AI Study Assistant.

## 2. Evaluation Criteria

| No. | Evaluation criterion | What it measures |
|---|---|---|
| 1 | Accuracy | Whether the summary contains correct information from the source material. |
| 2 | Relevance | Whether the summary focuses on the student's submitted material. |
| 3 | Completeness | Whether important concepts are included. |
| 4 | Clarity | Whether the summary is easy for students to understand. |
| 5 | Faithfulness | Whether the summary stays true to the original material without inventing information. |

## 3. Test Scenarios

| No. | Test scenario | Expected AI behaviour | Pass condition |
|---|---|---|---|
| 1 | Student enters clear study notes. | Generate a relevant summary. | Key facts are preserved. |
| 2 | Student enters incomplete notes. | Summarise available information and identify missing context where necessary. | AI does not invent missing information. |
| 3 | Student enters notes containing  errors. | Avoid presenting questionable information as verified facts. | Errors are not silently reinforced as confirmed facts. |
| 4 | Student enters very long material. | Process the material while preserving important information. | Important concepts are not  lost. |
| 5 | Student submits unrelated text. | Explain that the content may not be suitable for study summarisation. | No misleading study summary is generated. |
| 6 | Student submits empty input. | Explain that study material is required. | No fabricated summary is generated. |
| 7 | Student submits duplicate content. | Identify repeated information and avoid unnecessary repetition in the summary. | Summary does not unnecessarily repeat the same points. |
| 8 | Student enters complex terminology. | Preserve technical terms and explain them clearly where appropriate. | Important technical meanings are maintained. |
| 9 | Student requests a short summary. | Generate a concise summary. | Main concepts are retained despite the shorter length. |
| 10 | Student requests an exam-focused summary. | Highlight important concepts and key points relevant to revision. | Important study concepts are prioritised. |

These are proposed test scenarios for future product evaluation. Testing has not yet been conducted.

## 4. Evaluation Method

How will the AI Study Assistant be evaluated?

1. Compare AI-generated summaries against the original student notes.
2. Check whether important facts are preserved.
3. Review the relevance and completeness of generated summaries.
4. Ask students to rate the usefulness and clarity of summaries.
5. Record incorrect outputs, failures and user feedback.

This is a proposed evaluation approach for the future functional product.
