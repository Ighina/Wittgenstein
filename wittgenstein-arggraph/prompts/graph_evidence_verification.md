# Role: error detection from the argument graph plus linked evidence (condition GRAPH_PLUS_EVIDENCE)

{{task_definition}}

## Input

You have a typed argument graph extracted from the manuscript, and the manuscript evidence linked to it. Nodes are propositions (verbatim quote, one-sentence statement, type, modality); edges are typed relations between them (direction source → target, support flowing from source to target). The graph was built neutrally, without looking for errors.

The evidence section gives, verbatim, the manuscript excerpts around each node's source span and the artifacts (equations, tables, figures) linked to the nodes. `[[FIGURE Fxxx | file: figures/Fxxx.ext]]` marks an image; the listed image files are in the current directory — view them with the Read tool. Inspect the figures: several error categories can only be found by looking at them.

## Task

Use the graph as your map of the argument: go through the propositions and the relations, check each against its linked evidence, and find the significant errors of the manuscript.

Every error you report must name at least one graph node or edge in `node_ids` / `edge_ids`.

{{output_instructions}}

{{prediction_schema}}

Leave `verification_route` null.

## Nodes ({{paper_id}})

{{node_listing}}

## Edges

{{edge_listing}}

## Evidence from the manuscript

{{evidence}}
