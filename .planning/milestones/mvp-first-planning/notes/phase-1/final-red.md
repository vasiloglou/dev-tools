# Focused review · regression controls

On beast-3 I applied [the regression patch](final-red.patch) to 9f981cba. Its product is unchanged from 4a4905e8. Patch SHA-256 e7a814c6f7e84047dc37774cf827b188ebbeb116e6d0235133d14a2f9c5cafa3. This check used six pytest workers.

    $ uv run --no-project --python 3.11 --with pytest python -m pytest -q tests/test_tools.py -k 'mvp_first_marker or mvp_first_pin_boundaries or mvp_first_physical_lines'
    26 failed, 2 passed in 12.60s
    exit 1

Both installed readers kept the physical-line control green. Each refused all six legal prose, reference or heading cases. Each overlooked four malformed or decorated values and accepted both invalid pin changes. The extended earlier cases also exposed a missing refusal in each reader.

The review identified errors in the new recognition logic. The repair must examine the declaration value as a whole and preserve every physical boundary in the original project. Keep all existing controls and rerun the approved selection. The two rounds are complete. No new review decision follows from a successful regression run.
