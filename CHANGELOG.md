# Web-LGSM Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [v1.10.2 - 2026-12-27]

### Fixed

- Fix login 2FA to not crash (#72)
- Fix vulnerability in cron tab editor where allow custom jobs was not being enforced.

## [v1.10.1 - 2026-11-06]

### Added

- New procedure for listing jobs (aka reinvent crontab -l as json rpc procedure).

### Changed

- Make `CronScheduler.list()` use json rpc service for listing jobs.
- Update Werkzeug to 3.1.9 in requirements.txt.
- Restructure `read_changelog` to make clean arch.
- Change logo image to new original mark.

### Fixed

- Fix cron descriptions to be more natural language + fix `*/x` syntax issue. (Resolves [Issue 69](https://github.com/BlueSquare23/web-lgsm/issues/69)) 
- Fix cron comment edit creating duplicate jobs by making idempotent on JOB-SHORT-UUID. (Resolves [Issue 69](https://github.com/BlueSquare23/web-lgsm/issues/69))

## [v1.10.0 - 2026-08-26]

### Added

- Add new file manager interface for viewing, editing, uploading, and downloading files and directories.
- Add new mechanism for interacting with alt users via novel multi-user RPC backend (MultiUserRPCService), replacing the old user mod service.
- Add per-user RPC server daemons managed via systemd, with a supervisor layer for health checks and auto-restart on crash.
- Add manual reset for RPC service daemons to the settings page.
- Add custom exclude mechanism (with globs) for exempting files and dirs from the file manager.
- Add file/dir permissions to the file manager (admins get full access, non-admin users can be granted full or read-only access).
- Add audit logging for file manager actions (create, delete, edit, rename).
- Add Swagger docs for the new file manager API routes.
- Add progress bar to file uploads (via XHR).
- Add support for arbitrary download file sizes and make direct download bypass mimetype restrictions.
- Add use setfacl for the `copy_tmp` procedure instead of group chown (fixes intermittent staleness bug).
- Add `APP_GROUP` setting (renamed from `install_conf.json` to `app_conf.json`).

### Changed

- Add bundled JS to repo instead of installing npm and node modules at install time.
- Flesh out JSON RPC service for running code as alt users.
- Refactor form classes into one class per file for better developer ergonomics.
- Replace old hardcoded file edit page with new file manager.
- Rework file upload/download to stream via temp files instead of through the RPC socket, avoiding OOM killer on large files.
- Update route code to call new interface use-case shortcuts instead of calling the container directly.
- Refresh README (added 2FA to features list, general cleanup).
- Add docs on the new JSON RPC system.

### Fixed

- Fix bug on settings page that was clearing server side cache every settings submit.
- Fix cancel buttons in modals submitting instead of canceling.
- Fix delete jobs from db when deleting game server.
- Remove extra scroll bars for terminal on install & controls pages.
- Fix .replace calls to strip `:` chars from game server names
- Remove screen clear from install output print
- Form classes, re-add placeholders after restructure.
- Fix existing test suite so all tests pass again.
- Import cleanup with pylint.

## [v1.9.2 - 2026-04-18]

### Added

- Add new consistent layout and styling to all app's pages.

### Fixed

- Restructured forms classes. Broke things up, one form class per file.

### Changed

- Consistent header card
- Dark themed Bootstrap cards
- Cleaner form layout
- Styled table container
- Improved pagination UI
- Consistent icons + spacing
- Better visual hierarchy

## [v1.9.1 - 2026-04-11]

### Added

- New docs on [Application's Software Architecture](docs/architecture.md)
- New security headers for XSS Protection and a proper Content Security Policy.
- New display "unmanaged" cronjobs for admins ([Addresses #issue-49](https://github.com/BlueSquare23/web-lgsm/issues/49))
- New options for home page game server listing sort order! ([Resolves #issue-55](https://github.com/BlueSquare23/web-lgsm/issues/55))

### Changed

- Refreshed documentation in light of recent changes.
- Reorganized app dir folder structure to reflect new architectural layers.
- Change app to use _user module service_ for managing cronjobs instead of _ansible connector_.
- **!!!COMPLETE BACKEND CLEAN ARCHITECTURE OVERHAUL!!!**
- The majority of application's code has been restructured to use a [_Clean Architecture_](https://blog.cleancoder.com/uncle-bob/2012/08/13/the-clean-architecture.html).

### Fixed

- Fix minor `root_install.sh` fatal mkdir call.
- Make cron schedule expression English translation to sound more natural.
- Fix circular imports by separating code into clean layers of responsibility.

## [v1.9.0 - 2026-02-08]

### Added

- New form to edit server details before installation on install page.
- Begin re-architecture efforts to enable continued app growth.
- New new alt user management system to allow running as other users via
  sudoers instead of over SSH.

### Changed

- Use flask cache for tmux socket name caching now.
- Restructured app directory to better house individual app components.
- Broke up monolithic `views.py`, `auth.py`, and `utils.py` into modular components.
- Change user permission structure (**BREAKING CHANGE!** :warning: See FAQ 13)
- Rename "Command" to "Controls" through projects source (where applicable).

### Fixed

- Fix bug with npm install on Debian ([#discussion-60](https://github.com/BlueSquare23/web-lgsm/discussions/60)).
- Fix bug with term not scaling on dynamic user resize.
- Upgrade pip requirement `requests` to v2.32.5 (thanks dependabot!).

## [v1.8.6 - 2025-11-22]

### Added

- Add basic anti-brute force lockout protection to login page.
- Add ability to toggle password visibility to all password forms.
- Add ability to reset TOTP 2fa secret via web-lgsm.py script.
- Add TOTP Two Factor Auth option for web panel login!
- Add Password Strength indicator to password setup fields.

### Changed

- Change style for Edit User page, integrate password strength indicator.
- Change style for Setup page, integrate password strength indicator.

### Fixed

- Fix delete server with jobs to cleanup jobs first.
- Fix alert messages to push down rest of page.

## [v1.8.5 - 2025-08-17]

### Added

- Add ability to edit GameServer info via existing `/add` page / route.
- Add new audit log file and interface for searching recent log entries.
- Add jinja2 extension for loop controls to enable `continue` & `break` in templates.
- Add caching for authed ssh client objects to cut down ssh response times.
- Add new cronjob manager interface for manipulating system's crontab.

### Changed

- Change install page layout and add pictures for game servers!
- Remove unique constraint on GameServer names.
- Upgrade project to use Bootstrap 5.3.7.

### Fixed

- Fix web-lgsm docker start race condition [Issue #44](https://github.com/bluesquare23/web-lgsm/issues/44)
- Fix headless auto updates by coming up with new update mechanism.
- Fix alert bootstrap / html to make backend alerts dismissible.

## [v1.8.4] - 2025-06-15

### Added

- Add Flask-Cache caching for cfg buttons on controls page.
- Add fully fleshed-out [DESIGN.md](https://github.com/BlueSquare23/web-lgsm/blob/master/docs/DESIGN.md) doc.
- Add Flask-Migrate (Alembic) for handling database migrations between versions.
- Add code coverage report as CI/CD artifact for later perusing.
- Add documentation about test code.

### Changed

- Improved testing infrastructure to level ground for continued growth.
- Change auth cookies from `SameSite: None` to `SameSite: Lax` for sec reasons.
- Change edit page to accept `cfg_path` & `server_id` via GET args.
- Change form handling to use Flask-WTF & WTForms for validation.
- Restructure test code to ensure _independence_ and _idempotency_.

### Fixed

- Fix `install.sh --docker` for Debian. [Github Issue](https://github.com/BlueSquare23/web-lgsm/issues/41)
- Fix CSRF vulnerabilities in applications forms with Flask-WTF & WTForms.
- Fix core update mechanism in `web-lgsm.py`, with Alembic for database upgrades.
- Fix test code to ensure every test can be run in isolation and its pass/fail
  status will not affect any other tests.

---

## [v1.8.3] - 2025-04-11

### Added

- Add builtin swagger documentation for project's API.
- Make new /api/delete API route for removing game servers.
- Create `api.py` file for holding API routes.
- Add `processes_global.py` as module level singleton for holding process objects.
  - List of `proc_info` objects. Global singleton shared between Views, Utils, & API.
- Add `uninstall.sh` script for removing system level components of web app.

### Changed

- Make individual & multi GameServer delete buttons work via new API route.
- Make API endpoints utilize real `flask_restful` module for building out API.
- Transition codebase to use game server ID instead of name as main identifier.
- Make GameServers use UUIDs now for primary key.
- Make `install.sh` install playbooks, venv, and `ansible_connector.py` as root
  in system level directories for security reasons.

### Fixed

- Fix install output being displayed on Controls page immediately following
  GameServer install. Now output is cleared post install.
- Fix tests to work with newest changes.
- Fix cached null socket file name after fresh install bug. 
  - Now on game server start, will purge cache entry if socket file name is null.

---

## [v1.8.2] - 2025-03-30

### Added

- Add `main.conf.local` override file. For if users would like to keep a local
  copy of the `main.conf` file that will be ignored by updates.
- Add `main.conf` options for `cert` and `key` to enable SSL for Gunicorn server.
- Add new changelog html page / route that reads from local copy of this file.
- Add iframe include for changelog on about page.

### Changed

- Remove now deprecated temp sudoers rule add for non-same user game server
  install playbook.
- Change docker deployment to work via single user mode.
- Change supported versions in `SECURITY.md`, deprecate v1.7.x.
- Mark `web-lgsm.py --update` flag as broken atm. Will fix soon.

### Fixed

- Fix install same/single user mode to install required apt requirements.

---

## [v1.8.1] - 2025-03-22

### Added

- New `docs/DESIGN.md` design document file to help others understand how the
  app is built.

### Added

- New `CHANGELOG.md` file for keeping track of changes.

### Fixed

- Fix bug for local install same user status indicators.

---

