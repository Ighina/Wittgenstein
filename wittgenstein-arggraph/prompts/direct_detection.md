# Role: direct error detection (condition DIRECT)

{{task_definition}}

## Input

The full manuscript text is given below. Figures are not inline: each `[[FIGURE Fxxx | file: figures/Fxxx.ext]]` placeholder marks where an image appeared, and the image file is in the current directory — view it with the Read tool. Inspect the figures: several error categories can only be found by looking at them.

Artifact index:

{{artifact_index}}

## Task

Read the whole manuscript and find its significant errors.

{{output_instructions}}

{{prediction_schema}}

Leave `node_ids` and `edge_ids` empty and `verification_route` null.

## Manuscript ({{paper_id}})

<manuscript>
{{paper_text}}
</manuscript>
