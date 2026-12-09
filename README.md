# Inventory Management System

A desktop inventory management system for a small shop, written in Python with PyQt5 and SQLite. One application, three roles: a manager who runs the catalogue and the staff, employees who handle stock and orders, and customers who browse products and place orders.

I built this as a personal project between December 2024 and August 2025 to teach myself database design and how to structure a desktop application. It is unfinished. The data layer and the role-based navigation work end to end, the screens are designed and wired into the navigation, but the save logic behind several of them is still a stub. What follows is a straight account of where it stands.

## Screens

These are the Qt Designer layouts as Qt renders them. The counters and the rows in the dashboard table are the placeholders from the design files; the code fills them in at runtime.

![Sign in and sign up](screenshots/sign-in.png)

![Manager dashboard](screenshots/manager-dashboard.png)

![Add employee](screenshots/add-employee.png)

![Reports](screenshots/reports.png)

## What works today

**Login and roles.** Accounts live in `user_list` with a `role_id` of 1 (Manager), 2 (Employee) or 3 (Customer). After login the app loads a different set of screens for each role and gives each role its own side menu. Accounts carry a `verify` flag: an employee who signs up starts unverified and is told to contact the manager instead of being let in.

**Sign-up.** New accounts pick a role. Choosing Manager asks for the admin password first; choosing Employee creates the account unverified so the manager has to approve it. Passwords are checked for length (8 to 16 characters). A profile picture can be browsed for and is copied into `Img/Profiles`.

**Dashboards.** Three separate layouts. The manager sees how many employees, customers and products exist. The employee sees their orders, their reports and the customer count. The customer sees their order count and the total value they have spent, summed from `detail_list`.

**Product catalogue.** Read from `product`, joined to `category`, and shown as a list with the image, SKU, price, quantity and category name for each item.

**Employees (manager only).** A table of every `role_id = 2` account with its verification status. Selecting a row loads that employee into the form, and the manager can change their status and date of birth and save.

**Profile.** Avatar display and image upload, shared by every screen through the same helper.

## What is unfinished

- **Adding a product.** The form opens (`GUI/Manager UI/AddProducts.ui`) and the image browse works, but no insert is wired up, so nothing is saved.
- **Orders and reports.** `addOrderFun` and `addReportFun` only print to the console.
- **Reports.** The layout has the three charts, the date range and the export buttons, but the only thing drawn is a hardcoded curve; the export buttons are not connected.
- **Dashboard tables.** Filled with placeholder rows ("1st Employee", "0000") rather than live queries.
- **Product edit and delete.** `updateEntry` and `deleteEntry` exist in the SQL helper and are used by the employee screen, but they are not connected to the product screen.
- **A known crash.** Pressing the Dashboard button while the Dashboard is already open takes the app down. I left a note about it at the end of `main.py`.
- **The entry point.** `if __name__ == "__main__"` calls `statisticsUsingMat()`, an early matplotlib animation experiment, rather than the application. Calling `openDashboard()` starts the app.
- **`test.py`** is a scratch file left over from an abandoned attempt at a string permutation loop. Nothing imports it.

## Database

Seven tables. The role ids are hardcoded in the code (1 Manager, 2 Employee, 3 Customer).

| Table | Columns | Notes |
| --- | --- | --- |
| `role` | `id`, `name` | |
| `category` | `id`, `name` | |
| `user_list` | `id`, `username`, `password`, `fname`, `lname`, `birthday`, `role_id`, `image`, `verify` | `role_id` references `role`; `verify` defaults to 0 |
| `product` | `sku`, `name`, `price`, `qty`, `cat_id`, `image` | `cat_id` references `category` |
| `order_list` | `id`, `status`, `order_date`, `qty`, `user_id` | `user_id` references `user_list` |
| `detail_list` | `order_id`, `product_id`, `qty`, `total_value` | composite primary key on `order_id` and `product_id` |
| `report` | `id`, `type`, `report_date`, `user_id` | `user_id` references `user_list` |

The database file is not committed. `main.py` builds all seven tables from the DDL embedded in it whenever `database/inventory.db` is missing, so the database is created on first launch; the `database/` folder has to exist for that to work. Everything starts empty, so the first account has to be created from the sign-up screen. Choosing Manager there asks for the admin password, which makes it the fastest way in.

Two versions of the schema exist and they have drifted apart. `main.py` creates the tables itself if the database file is missing, and `Inventory System Queries.sql` holds the same DDL plus a reset script. The `.sql` file was written before `user_list` gained `username`, `password`, `image` and `verify`, and before `product` gained `image` and `emp_id`, so it no longer matches either `main.py` or the database it creates. Reconciling them is on the list below.

## Project layout

```
main.py                        the whole application: SQL helper, login, navigation, per-role screens
Icons_rc.py                    compiled Qt resources, generated from Img/Icons.qrc
Inventory System Queries.sql   schema and reset script
GUI/                           Qt Designer forms, one per screen and per role
Img/                           icons, product photos, profile pictures
database/                      the SQLite file is created here on first launch
screenshots/                   the screen captures above
test.py                        scratch file, unused
requirements.txt
```

## Running it

Windows, Python 3.9, PyQt5. The paths are built with backslashes, so it does not run on macOS or Linux as it stands.

```
pip install -r requirements.txt
python main.py
```

As it stands `python main.py` opens the matplotlib experiment. To start the application, change the last block to call `openDashboard()`.

On the first launch the database is created empty. Sign up as a Manager (the admin password is checked in `signInFunction`) and the rest of the app opens up from there.

## Known limitations

- SQL is assembled with f-strings rather than parameterised queries, so anything that reaches a query can reach the database with it.
- Passwords are stored in `user_list` as plain text, and sign-up prints them to the console.
- Every path is a Windows path built by string concatenation, so the app does not run on macOS or Linux.
- Several blocks catch every exception and pass, which hides real failures around database creation and login.
- Navigation reloads a `.ui` file into the same window object instead of pushing screens, which is why reopening the dashboard from itself takes the app down.
- No tests, and no separation between the data layer and the UI.

## What I would change next

- Close out the limitations above: hashed passwords, parameterised queries, and real error handling instead of swallowed exceptions.
- Split the 927-line `main.py` into a data layer and one module per screen, with a single controller for navigation.
- Finish the add and edit flows for products, orders and reports, and feed the report charts from `order_list` and `detail_list`.
- Replace the hardcoded Windows paths with `pathlib`.
- Reconcile the schema in `main.py`, in the `.sql` file and in the database it creates, and add tests for the SQL helper.

## Status

Personal project, December 2024 to August 2025, stopped while it was still unfinished.
