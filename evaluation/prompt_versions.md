# Prompt Version Evaluation

## Overview
Three prompt versions were developed and tested for the RAG-based knowledge assistant.
The goal was to improve:
- Answer accuracy
- Context grounding
- Missing-information handling
- Hallucination prevention
- Relevance and conciseness
Each version was tested using the same 20 test questions.

## Prompt V1

### Approach
V1 establishes the basic behavior of the RAG assistant.
It instructs the model to:
- Answer questions using the provided context.
- Avoid relying on information outside the context.
- Provide an appropriate response when the information is unavailable.

### Purpose
V1 was used as the baseline prompt.
It provides a reference point for comparing the improvements made in later versions.

## Prompt V2

### Changes from V1
V2 strengthens the instructions for:
- Using only the retrieved context.
- Handling missing information more carefully.
- Avoiding unsupported claims.
- Providing complete answers when relevant information is available.

### Reason for the changes
The goal was to improve factual accuracy and completeness while reducing the possibility of hallucinations.
V2 was designed to give the model clearer instructions about when it should answer and when it should state that the information is not available.

## Prompt V3

### Changes from V2
V3 further emphasizes:
- Direct answers.
- Concise responses.
- Relevance to the user's question.
- Avoiding unnecessary information.
- Maintaining context grounding.

### Reason for the changes
The goal was to make responses more focused and concise while preserving the grounding and hallucination-control behavior of the previous versions.

## Evaluation Method
All three prompt versions were tested using the same 20 test questions.
The test set included:
- Direct questions
- Ambiguous questions
- Questions requiring information from multiple parts of the context
- Questions where information was unavailable
- Incorrectly assumed questions
- Out-of-scope questions

This resulted in:
**20 questions × 3 prompt versions = 60 responses**

Each response was evaluated using five criteria:
1. Accuracy
2. Relevance
3. Completeness
4. Groundedness
5. Hallucination Control
Each criterion was scored from 1 to 5.

## Results
| Prompt Version | Overall Score |
|----------------|--------------:|
|      V1        |    4.67 / 5   |
|      V2        |    4.73 / 5   |
|      V3        |    4.69 / 5   |

### Best Prompt
V2 achieved the highest overall score of 4.73/5.
V2 provided the best balance between accuracy and completeness while maintaining strong groundedness and hallucination control.
V3 achieved the highest relevance score, but its completeness score was slightly lower.
Therefore, **V2 was selected as the final prompt version.**