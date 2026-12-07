# Design and reproduction

The JSON object has a positive `next_id` and a `tasks` list. Each task has a unique positive integer ID below `next_id`, a nonblank title (maximum 120 characters), an ISO calendar due date, and a boolean `completed`. IDs are not reused after a task is deleted. Tasks sort by due date, then ID. Completion is idempotent; unknown IDs are refused. A corrupt or invalid file is not silently replaced.

The CLI handles arguments and output, the service owns operations, the model validates inputs, and storage owns disk access. This prevents terminal parsing from being mixed into persistence. The checked-in sample demonstrates both completion states; automated tests cover missing/empty data separately. There are no third-party dependencies or external services to configure.

To reproduce from a clean checkout: run the README setup, list the two sample tasks, add a third, complete it, restart the CLI and list again. Then delete only the third task. Run the test command; all tests must pass independently of local data. Starting a second data file is supported through `--data`.

Atomic writes use a temporary file in the same directory and `os.replace`, after JSON validation. This does not implement multi-process locking or protect against manual concurrent edits. Local file permissions and backups remain the operator's responsibility. All repository samples are synthetic, with no real student records or embedded credentials.
