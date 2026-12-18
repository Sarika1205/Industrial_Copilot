from copilot.tools import manuals

DOC = """# PMP-11 Coolant Pump

Doc MAN-PMP-011 Rev C

## Lockout/Tagout

""" + "\n".join(f"{i}. Step number {i} with enough words to take up some room on the line." for i in range(1, 40)) + """

## Specifications

Flow 42 m3/h at 4.2 bar.
"""


def test_chunks_respect_size_and_keep_sections():
    sections = manuals._sections(DOC)
    by_name = {name: (crumb, body) for name, crumb, body in sections}
    assert by_name["Lockout/Tagout"][0] == "PMP-11 Coolant Pump"
    assert "Specifications" in by_name

    body = by_name["Lockout/Tagout"][1]
    chunks = manuals._split(body)
    assert len(chunks) > 1
    assert all(len(c) <= manuals.CHUNK_CHARS + 120 for c in chunks)
    # consecutive chunks share a tail so a step is never cut off from its neighbour
    assert chunks[0].splitlines()[-1] in chunks[1]
