"""Everything that depends on the portal's pages, plus pamcli's defaults.

If the portal changes, this is the file to update; `pamcli discover`
shows the login page's current fields."""

import re

# Labels/button text on the portal's login screens.
TEXT = {
    "accept_button": "Accept",
    "username_label": "Username",
    "password_label": "Password",
    "login_button": "Log In",
    "totp_heading": "TOTP - Enter Token",
    "totp_submit_button": "Submit",
}

# Some users land on the portal's app dashboard after login instead of the
# vault. The vault's Accounts page is the same site with this URL hash.
VAULT_ACCOUNTS_HASH = "!/ps/portal?tab=accounts"

# If the dashboard can't be left by its address, the card that opens the
# vault is the one whose heading has the word "password"; the other cards
# don't.
DASHBOARD_CARD_HEADING = re.compile(r"\bpassword\b", re.IGNORECASE)

# The TOTP field. Its id changes on every page load, so it's found by its
# name attribute.
TOTP_INPUT_SELECTOR = "input[name='twofaprompt']"

DEFAULT_TIMEOUT_MS = 30_000

# Grid rows and their account-name and Access cells. The Access cell isn't a
# real button, so it's found by its column id.
# ":visible" skips rows the Quick filter has hidden.
GRID_ROW_SELECTOR = "tr.grid__row:visible"
ACCOUNT_NAME_CELL_SELECTOR = "td[data-column-id='AccountName']"
# The account's directory (domain): with the account name, what tells one
# account from another that has the same name.
DIRECTORY_CELL_SELECTOR = "td[data-column-id='AccountDomainName']"
ACCESS_CELL_SELECTOR = "td[data-column-id='AccessButton']"

# Account category buttons on the Accounts tab. An IP with no accounts in
# the main category is looked up in the fallback one.
MAIN_ACCOUNT_CATEGORY = "Directory Linked Accounts"
FALLBACK_ACCOUNT_CATEGORY = "Local Accounts"

# The Access dialog's Submit Request tab, which only requests access. Every
# tab has its own Hours and Reason fields, so searches stay inside this one.
REQUEST_TAB_NAME = "Submit Request"
REQUEST_SCOPE = "ps-request-access"

# Shown in the Access dialog, instead of the Hours and Reason fields, when the
# account already has an active request. The notice also says until when
# that request is valid.
EXISTING_REQUEST_TEXT = "An existing active request for this account can be reused"

# Labels of the Submit Request tab's access switches.
SSH_SWITCH_NAME = "SSH Session"
PASSKEY_SWITCH_NAME = "Password"

# Access types for -A and "access": ssh, pass (the passkey only), both.
ACCESS_TYPES = ("ssh", "pass", "both")
DEFAULT_ACCESS = "ssh"

DEFAULT_SESSION_HOURS = 12
MAX_SESSION_HOURS = 12
