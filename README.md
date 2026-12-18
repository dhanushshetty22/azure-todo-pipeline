
## Automated Testing

This project uses pytest to test the To-Do application.

### Test cases
- Add a task
- Reject an empty task
- View tasks
- Delete a task
- Handle invalid task deletion
- Mark a task as completed
- Prevent repeated completion
- Handle invalid task completion

### Run tests locally

```bash
python -m pip install -r requirements.txt
python -m pytest -v
```

GitHub Actions automatically runs these tests when code is pushed to the main branch or a pull request is created.
