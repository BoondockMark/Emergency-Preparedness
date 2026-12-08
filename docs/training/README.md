# Training Appendix

Facilitator-led practice for La Habra Heights Fire Watch. File printed
packets behind a **Training** divider. Keep facilitator pages and answer keys
with the instructor when handing out participant materials.

## Verify Before You Relay

**Draft for review.** The [seven-page printable packet](verify-before-you-relay.pdf)
covers a 30-minute tabletop for about 20 people and a 10-minute optional
live-radio round. It includes a run sheet, facilitator answer key, cut-out
role and scenario cards, and a verification log. The optional round practices
giving simulated emergency traffic priority on a directed net.

The packet accompanies [COM-002, Radio Usage and Etiquette](../../handouts/alerts-communication/COM-002-heights-6-radio-communications.md)
and [COM-007, Rumor Control and Verifying Emergency Information](../../handouts/alerts-communication/COM-007-rumor-control.md).

Print single-sided on US Letter at actual size. For five groups, print
pages 1–2 once and pages 3–5 five times. For the optional live-radio round,
also print pages 6–7 once. Cut pages 3, 4, and 7 along the dashed lines.

The appendix is a separate print insert alongside the generated binder.
Instructor materials are managed here. The resident-facing Moodle publication
uses the existing binder workflow.

## Rebuild the packet

Edit [build_packet.py](build_packet.py) and run the following from the
repository root with Python, ReportLab 4.4.9, and the DejaVu Sans fonts installed.

```sh
python docs/training/build_packet.py
```

Use `--font-dir /path/to/fonts` if the two DejaVu Sans TTF files are elsewhere.
The script writes the PDF next to the source. Check each page and the cut lines
at actual size before submitting changes for review.
