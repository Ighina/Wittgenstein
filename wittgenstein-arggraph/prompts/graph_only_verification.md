# Role: error detection from the argument graph alone (condition GRAPH_ONLY)

{{task_definition}}

## Input

You do **not** have the manuscript. You have only a typed argument graph extracted from it: nodes are propositions (with a verbatim quote from the manuscript, a one-sentence statement, a type and a modality), and edges are typed relations between them (direction source → target, support flowing from source to target). The graph was built neutrally, without looking for errors. No figures, tables or surrounding text are available.

## Task

Find the significant errors of the manuscript that are detectable from this graph: propositions that are wrong as quoted, propositions that conflict with each other, and relations that do not hold.

Every error you report must name at least one graph node or edge in `node_ids` / `edge_ids`. Give `location` from the section recorded on the node plus whatever the quote identifies (equation, theorem, figure, table).

{{output_instructions}}

{{prediction_schema}}

Leave `verification_route` null.

## Nodes ({{paper_id}})

{{node_listing}}

## Edges

{{edge_listing}}
