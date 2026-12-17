# Baselight and Xytech Frame Matcher

A colorist flags individual frames in Baselight. The cleanup team needs a list of shots using the storage paths in a Xytech work order. This Python script matches the paths across the two systems and writes one CSV row per matched location.

## Project requirements

- Read the location lines from a Xytech work order and ignore the surrounding notes.
- Match the shared part of each path even when the storage roots differ.
- Combine multiple entries for the same location. Collapse consecutive frames into ranges and keep isolated frame numbers.
- Rebuild the CSV on each run so a second run leaves the same result.

## Run the sample

The two text files contain a fictional work order. Run from the repository root with Python 3.14. The script uses only the standard library.

```sh
python main.py
```

Open `frame_ranges.csv`. The file has two columns and no header.

| Work order location | Frames |
| --- | --- |
| `/archive/production/Harbor/reel1/pier` | 10-12, 18, 31-32 |
| `/archive/production/Harbor/reel1/boat` | 22, 24-25 |

## QA checks

The pier appears twice in [the Baselight export](baselight.txt). Both entries should land on one row. The sky shot appears only in [the work order](workorder.txt), so it should be absent from the CSV. Run the command again and check that there are still two rows.

The matcher assumes a consistent directory depth in the work order and ascending frame numbers for each location. It preserves the input order.
