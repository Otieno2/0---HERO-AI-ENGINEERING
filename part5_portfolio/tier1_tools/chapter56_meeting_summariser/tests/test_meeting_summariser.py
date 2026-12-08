from meeting_summariser.core import extract_minutes, parse_transcript, validate_quotes


def test_parse_vtt_speaker_and_time():
    segments = parse_transcript("WEBVTT\n\n00:00:01.000 --> 00:00:03.000\nPat: Hello there.\n")
    assert len(segments) == 1
    assert segments[0].speaker == "Pat"
    assert segments[0].timestamp == "00:00:01.000"


def test_extract_decision_action_and_question():
    text = "Pat: We agreed to meet Friday.\nBrian: I will book the room.\nAlex: Who brings laptops?"
    minutes = extract_minutes(parse_transcript(text))
    assert len(minutes["decisions"]) == 1
    assert len(minutes["action_items"]) == 1
    assert len(minutes["open_questions"]) == 1
    assert not validate_quotes(minutes, text)


def test_quote_warning_detects_fabricated_evidence():
    minutes = {"decisions": [{"text": "x", "evidence_quote": "this was never said"}]}
    assert "decisions[0] quote was not found" in validate_quotes(minutes, "ordinary meeting text")[0]
