# Utility Scripts

This folder contains administrative utility scripts for managing the application.

## Available Scripts

### list_users.py
Lists all users in the database with their roles and status.
```bash
python utils/list_users.py
```

### make_admin.py
Promotes a user to admin role.
```bash
python utils/make_admin.py <username>
```

### reset_password.py
Resets a user's password.
```bash
python utils/reset_password.py <username> <new_password>
```

### check_posts.py
Checks for orphaned posts (posts without authors).
```bash
python utils/check_posts.py
```

### cleanup_orphaned_posts.py
Deletes posts with no author (interactive).
```bash
python utils/cleanup_orphaned_posts.py
```
