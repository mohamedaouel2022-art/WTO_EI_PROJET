# World Trade & Policy Monitor

A Streamlit application for exploring international trade flows, country-level economic indicators, and selected tariff and sanctions events.

## Run locally

```bash
pip install -r requirements.txt
streamlit run streamlit_app.py
```

## Interface updates

- A compact EN / FR language switch is available in the page header.
- The application uses a consistent light theme with a restrained slate/grey palette.
- The embedded trade map is forced into light mode regardless of the operating-system appearance setting.
- The obsolete “About the data” button and its hidden section have been removed.
- Decorative emoji have been removed from the main navigation and country controls.
- Chart styling has been standardized with a white background, slate typography, and subtle gridlines.

## Language coverage

The Streamlit analytics and sanctions tabs use the existing English/French translation catalogue. The map interface translates its main controls and common labels; historical event titles, source descriptions, and some underlying data labels may remain in their original English wording.
