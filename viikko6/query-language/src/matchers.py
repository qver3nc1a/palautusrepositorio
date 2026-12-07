class And:
    def __init__(self, *matchers):
        self._matchers = matchers

    def test(self, player):
        for matcher in self._matchers:
            if not matcher.test(player):
                return False

        return True


class PlaysIn:
    def __init__(self, team):
        self._team = team

    def test(self, player):
        return player.team == self._team


class HasAtLeast:
    def __init__(self, value, attr):
        self._value = value
        self._attr = attr

    def test(self, player):
        player_value = getattr(player, self._attr)

        return player_value >= self._value


class All:
    def test(self, player):
        return True


class Not:
    def __init__(self, matcher):
        self._matcher = matcher

    def test(self, player):
        return not self._matcher.test(player)


class HasFewerThan:
    def __init__(self, value, attr):
        self._value = value
        self._attr = attr

    def test(self, player):
        player_value = getattr(player, self._attr)

        return player_value < self._value


class Or:
    def __init__(self, *matchers):
        self._matchers = matchers

    def test(self, player):
        return any(matcher.test(player) for matcher in self._matchers)


class QueryBuilder:
    def __init__(self, matchers=()):
        self._matchers = matchers

    def one_of(self, *builders):
        matchers = []

        for builder in builders:
            matchers.append(builder.build())

        or_matcher = Or(*matchers)
        return QueryBuilder(self._matchers + (or_matcher,))

    def plays_in(self, team):
        return QueryBuilder(self._matchers + (PlaysIn(team),))

    def has_at_least(self, value, attr):
        return QueryBuilder(self._matchers + (HasAtLeast(value, attr),))

    def has_fewer_than(self, value, attr):
        return QueryBuilder(self._matchers + (HasFewerThan(value, attr),))

    def build(self):
        if not self._matchers:
            return All()
        return And(*self._matchers)


def _parse_atom(tokens, index):
    if index + 2 >= len(tokens):
        raise ValueError("Expected a complete condition")

    attribute, operator, value = tokens[index : index + 3]
    builder = QueryBuilder()

    if attribute == "team" and operator == "=":
        return builder.plays_in(value).build(), index + 3
    if attribute == "team":
        raise ValueError(f"Unsupported operator for team: {operator}")

    if attribute not in ("goals", "assists", "points"):
        raise ValueError(f"Unknown query attribute: {attribute}")

    try:
        number = int(value)
    except ValueError:
        raise ValueError(f"Expected an integer, got: {value}") from None

    if operator == ">=":
        return builder.has_at_least(number, attribute).build(), index + 3
    if operator == "<":
        return builder.has_fewer_than(number, attribute).build(), index + 3

    raise ValueError(f"Unsupported operator: {operator}")


class _QueryParser:
    def __init__(self, tokens):
        self._tokens = tokens
        self._index = 0

    def parse(self):
        matcher = self._parse_or()
        if self._index != len(self._tokens):
            raise ValueError(f"Unexpected token: {self._tokens[self._index]}")
        return matcher

    def _parse_or(self):
        matchers = [self._parse_and()]
        while self._consume("or"):
            matchers.append(self._parse_and())
        return matchers[0] if len(matchers) == 1 else Or(*matchers)

    def _parse_and(self):
        matchers = [self._parse_unary()]
        while self._consume("and"):
            matchers.append(self._parse_unary())
        return matchers[0] if len(matchers) == 1 else And(*matchers)

    def _parse_unary(self):
        negated = self._consume("not")
        if negated and self._peek() == "not":
            raise ValueError("Repeated not is not supported")

        matcher = self._parse_condition()
        return Not(matcher) if negated else matcher

    def _parse_condition(self):
        matcher, self._index = _parse_atom(self._tokens, self._index)
        return matcher

    def _consume(self, token):
        if self._peek() == token:
            self._index += 1
            return True
        return False

    def _peek(self):
        if self._index >= len(self._tokens):
            return None
        return self._tokens[self._index]


def parse(query):
    tokens = query.split()
    if not tokens:
        raise ValueError("Query cannot be empty")
    return _QueryParser(tokens).parse()
