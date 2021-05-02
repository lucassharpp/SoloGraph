"""Simple tests for the Idea helpers."""

from solograph.idea import Idea, IdeaAction


def test_idea_serialization_round_trip(tmp_path):
    idea = Idea(title="Watchful spark", area="research")
    idea.add_tag("bot")
    idea.add_action(IdeaAction(label="Make sketch"))

    payload = idea.to_dict()
    restored = Idea.from_dict(payload)

    assert restored.title == idea.title
    assert restored.area == idea.area
    assert restored.tags == idea.tags
    assert len(restored.actions) == 1


def test_actions_default_flags():
    action = IdeaAction(label="Double-check wiring")
    assert not action.done
