# Create Competition

> **Module:** `ssi_school_competition_operating_unit`\
> **Extends:** ssi_school_competition — model `school_competition`, aksi `01-create`

## Additional Fields

When this module is installed, the create form gains one optional field:

- **Operating Unit**: The operating unit this competition belongs to. Defaults to the
  current user's default operating unit, but may be changed. It can only be changed
  while the competition is in **Draft** status.

## Modified — Record Visibility

- The Competition list is now filtered by operating unit for users in the
  `Operating Unit` group (implied by the `Company` data ownership group). A user only
  sees competitions whose Operating Unit is one of their own assigned operating units.
  This is not a Flow step.
