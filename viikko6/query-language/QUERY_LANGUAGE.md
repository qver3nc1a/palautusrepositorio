# Query Language

The query language filters hockey players by team and statistics. Pass a query string to `parse` to create a matcher, then pass that matcher to `Statistics.matches`:

```python
from matchers import parse

matcher = parse("team = NYR and goals >= 10 and goals < 20")

for player in stats.matches(matcher):
    print(player)
```

## Syntax

Conditions and operators must be separated by whitespace. Keywords and attribute names are lowercase and case-sensitive.

| Condition | Meaning | Example |
| --- | --- | --- |
| `team = XXX` | Player belongs to the given team | `team = NYR` |
| `<attribute> >= <integer>` | Attribute is at least the given integer | `goals >= 10` |
| `<attribute> < <integer>` | Attribute is less than the given integer | `assists < 20` |
| `not <condition>` | Negates one condition | `not team = PHI` |
| `<condition> and <condition>` | Both conditions must match | `team = NYR and goals >= 10` |
| `<condition> or <condition>` | Either condition may match | `team = NYR or team = EDM` |

The numeric attributes are `goals`, `assists`, and `points`. The `points` value is the player's goals plus assists. `team` only supports `=`; numeric attributes support `>=` and `<`.

`not` applies to exactly one condition. Repeated `not` and parentheses are not supported. The operators bind in this order, from strongest to weakest:

1. `not`
2. `and`
3. `or`

For example:

```text
team = PHI and assists >= 10 and goals < 10 or team = EDM and points >= 50
```

is interpreted as:

```text
(team = PHI and assists >= 10 and goals < 10) or (team = EDM and points >= 50)
```

The grammar can be summarized as follows:

```mermaid
flowchart TD
    QUERY["Query"] --> OR_EXPR["OR expression"]
    OR_EXPR --> AND_EXPR["One or more AND expressions"]
    AND_EXPR --> UNARY["Optional not"]
    UNARY --> CONDITION["One condition"]
    CONDITION --> TEAM["team = XXX"]
    CONDITION --> AT_LEAST["attribute >= integer"]
    CONDITION --> FEWER["attribute < integer"]
```

## Implementation

`parse` splits the input into whitespace-delimited tokens and delegates to `_QueryParser`. The parser handles `or` expressions, then `and` expressions, then an optional `not`, which implements the precedence described above. `_parse_atom` translates each condition into a call to the existing `QueryBuilder` methods. It does not duplicate predicate evaluation.

The existing matcher classes perform the actual checks: `And` requires every child matcher to match, `Or` accepts any matching child, and `Not` inverts its child's result. The resulting matcher is compatible with `Statistics.matches`.

```mermaid
flowchart LR
    INPUT["parse(query)"] --> PARSER["_QueryParser"]
    PARSER --> ATOM["_parse_atom"]
    ATOM --> BUILDER["QueryBuilder"]
    BUILDER --> PREDICATE["PlaysIn / HasAtLeast / HasFewerThan"]
    PARSER --> COMPOSITE["Not / And / Or"]
    PREDICATE --> COMPOSITE
    COMPOSITE --> MATCHER["Matcher"]
    MATCHER --> FILTER["Statistics.matches"]
```

An empty query, an unknown attribute, an unsupported operator, a non-integer numeric value, or malformed syntax raises `ValueError`.

## Tests

Run the parser unit tests from the project root:

```sh
python3 -m unittest discover -s tests -v
```
