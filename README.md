# Student planner repository review

A working command-line student planner for fictional tasks. Add dated tasks, list them in due-date order, mark one complete and delete one. Each invocation reloads a JSON file, so changes persist between runs. No network, personal information, authentication or credentials are involved.

## Setup and dependencies
Python 3.9+; standard library only. `requirements.txt` explicitly records that no third-party packages are needed. Clone the repo and change into its directory. Then:
```sh
python3 --version
mkdir -p data
cp examples/sample-data.json data/planner.json
python3 -m planner list
```
The sample has two fictional tasks with IDs 1 and 2. Copying it again resets the local demo file; use a separate data path to keep another set of tasks.

## Usage
```sh
python3 -m planner add "Prepare lab notes" --due 2027-05-14
python3 -m planner list
python3 -m planner complete 3
python3 -m planner delete 3
python3 -m planner --data data/other.json list
```
With a fresh copy of the sample file, Add prints `Added task 3`. The list then contains that task, Complete changes only ID 3, and Delete removes only ID 3. A missing data file begins with an empty list; List prints `No tasks.`. Every amount of sample data is fictional; dates are local calendar dates, not reminders or time zones.

## Verify
```sh
python3 -m unittest discover -s tests -v
```
Sixteen isolated tests cover persistence, the actual CLI, empty data, validation, due-date sorting, selected completion/deletion, stable IDs, corrupt JSON preservation and sample loading. They use temporary directories and never alter your data file. No network or extra test dependency is required.

## Component map
- `planner/model.py`: title/date/schema validation.
- `planner/storage.py`: JSON load and atomic replacement after validation.
- `planner/service.py`: task operations and monotonically increasing local IDs.
- `planner/__main__.py`: argument parsing, output and plain error messages.
- `examples/sample-data.json`: deterministic fictional input.
- `tests/test_planner.py`: behavioral and CLI verification.
- `docs/design.md`: schema, error policy, trade-offs and limitations.

This is a single-user local tool. Atomic replacement avoids partially written JSON, but simultaneous writers are not coordinated. There is no cloud sync, account system, recurrence, reminder delivery or production security claim. Back up your file before manual editing. These limits are deliberate and separate from the implemented local task workflow.
