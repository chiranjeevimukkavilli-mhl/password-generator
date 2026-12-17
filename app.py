"""The page. It reads the forms, calls password_tools and shows the result."""

import streamlit as st

from password_tools.password_error import PasswordError
from password_tools.password_generator import (
    MAX_LENGTH,
    MIN_LENGTH,
    generate_password,
)
from password_tools.password_options import PasswordOptions
from password_tools.password_strength import PasswordStrength
from password_tools.personal_details_parser import parse_personal_details
from password_tools.strength_checker import check_strength

DEFAULT_LENGTH = 16
DEFAULT_SYMBOLS = "!@#$%^&*"
PRIVACY_NOTE = (
    "Your password and details are used only for this check and never saved."
)
REUSE_NOTE = (
    "Even a strong password is unsafe if it was leaked or is used on more than one site."
)


def show_page() -> None:
    st.set_page_config(page_title="Password Generator")
    st.title("Password Generator")
    generate_tab, check_tab = st.tabs(["Generate", "Check strength"])
    with generate_tab:
        show_generator()
    with check_tab:
        show_checker()


def show_generator() -> None:
    with st.form("generate_form"):
        options = PasswordOptions(
            length=st.slider(
                "Length", MIN_LENGTH, MAX_LENGTH, DEFAULT_LENGTH, key="length"
            ),
            has_uppercase=st.checkbox("Uppercase letters", True, key="uppercase"),
            has_lowercase=st.checkbox("Lowercase letters", True, key="lowercase"),
            has_digits=st.checkbox("Digits", True, key="digits"),
            has_symbols=st.checkbox("Symbols", True, key="symbols"),
            allowed_symbols=st.text_input(
                "Symbols the site allows", DEFAULT_SYMBOLS, key="allowed_symbols"
            ),
        )
        is_submitted = st.form_submit_button("Generate", type="primary")
    if not is_submitted:
        return

    try:
        password = generate_password(options)
    except PasswordError as error:
        st.error(str(error))
        return
    # A code box has a copy button and does not read * or $ as formatting.
    st.code(password, language=None, wrap_lines=True)
    show_strength(check_strength(password))


def show_checker() -> None:
    with st.form("check_form"):
        password = st.text_input("Password", type="password", key="password_to_check")
        words = st.text_input(
            "Words and numbers about you (optional)",
            placeholder="Names, nicknames, pets, city, phone number",
            help="Separate them with commas or spaces. Add people close to you too.",
            key="personal_words",
        )
        dates = st.text_input(
            "Dates that matter to you (optional)",
            placeholder="DD/MM/YYYY, DD/MM/YYYY",
            help="Birthdays and other dates, also of people close to you.",
            key="personal_dates",
        )
        st.markdown(PRIVACY_NOTE)
        is_submitted = st.form_submit_button("Check", type="primary")
    if not is_submitted:
        return

    try:
        strength = check_strength(password, parse_personal_details(words, dates))
    except PasswordError as error:
        st.error(str(error))
        return
    show_strength(strength)


def show_strength(strength: PasswordStrength) -> None:
    if strength.is_good_enough:
        st.success(f"{strength.label}: good enough")
    else:
        st.warning(f"{strength.label}: not good enough")
    if strength.warning:
        st.markdown(strength.warning)
    for tip in strength.tips:
        st.markdown(f"- {tip}")
    st.caption(REUSE_NOTE)


show_page()
