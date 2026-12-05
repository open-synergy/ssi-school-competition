# Create Competition Level

> **Module:** `ssi_school_competition`\
> **Model:** `school_competition_level`\
> **Menu:** School > Configuration > Competition > Competition Levels\
> **Actor:** user in group `Competition Level`

## Pre-Condition

- **Access:** User is in group `Competition Level`.

## Flow

1. Open the **School > Configuration > Competition > Competition Levels** menu.
2. Click the **New** button. **(14.0: "Create")**
3. Fill in the required fields:
   - **Name** _(required)_: The name of the level, e.g. "City", "Province".
   - **Code**: Type a unique identifier, or leave it as **/** to skip assigning one.
   - **Sequence**: The display order of the level in lists. Defaults to **10** — lower
     values appear first.
4. Click **Save**.

## Post-Condition

- A new Competition Level record is created and active.
