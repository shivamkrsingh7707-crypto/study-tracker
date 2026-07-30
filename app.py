import sys
import os
from datetime import date

from stdpvt import (
    add_study_data,
    get_study_data,
    write_private_note,
    get_private_notes,
    psw,
    psw2,
    _ensure_data_files,
)

import flet as ft

DATA_DIR = os.path.dirname(os.path.abspath(__file__))
_ensure_data_files(DATA_DIR)

LIGHT_PRIMARY = "#6750A4"
LIGHT_ON_PRIMARY = "#FFFFFF"
LIGHT_PRIMARY_CONTAINER = "#EADDFF"
LIGHT_SURFACE = "#FFFBFE"
LIGHT_SURFACE_CONTAINER = "#F3EDF7"
LIGHT_BACKGROUND = "#FFFBFE"
LIGHT_ON_SURFACE = "#1C1B1F"
LIGHT_OUTLINE = "#79747E"

DARK_PRIMARY = "#D0BCFF"
DARK_ON_PRIMARY = "#381E72"
DARK_PRIMARY_CONTAINER = "#4F378B"
DARK_SURFACE = "#1C1B1F"
DARK_SURFACE_CONTAINER = "#2B2930"
DARK_BACKGROUND = "#1C1B1F"
DARK_ON_SURFACE = "#E6E1E5"
DARK_OUTLINE = "#938F99"

def main(page: ft.Page):
    page.title = "Study Tracker"
    page.padding = 0
    page.window.width = 400
    page.window.height = 800
    # page.window.title_bar_hidden = True

    is_dark = False

    def set_theme(dark):
        nonlocal is_dark
        is_dark = dark
        primary = DARK_PRIMARY if dark else LIGHT_PRIMARY
        on_primary = DARK_ON_PRIMARY if dark else LIGHT_ON_PRIMARY
        primary_container = DARK_PRIMARY_CONTAINER if dark else LIGHT_PRIMARY_CONTAINER
        surface = DARK_SURFACE if dark else LIGHT_SURFACE
        surface_container = DARK_SURFACE_CONTAINER if dark else LIGHT_SURFACE_CONTAINER
        background = DARK_BACKGROUND if dark else LIGHT_BACKGROUND
        on_surface = DARK_ON_SURFACE if dark else LIGHT_ON_SURFACE
        outline = DARK_OUTLINE if dark else LIGHT_OUTLINE

        page.theme = ft.Theme(
            color_scheme=ft.ColorScheme(
                primary=primary,
                on_primary=on_primary,
                primary_container=primary_container,
                surface=surface,
                surface_container_lowest=background,
                surface_container_low=surface_container,
                surface_container=surface_container,
                surface_container_high=surface_container,
                surface_container_highest=surface_container,
                on_surface=on_surface,
                on_surface_variant=outline,
                outline=outline,
                secondary=primary,
                on_secondary=on_primary,
                secondary_container=primary_container,
                tertiary="#FFD8E4",
                error="#F2B8B5",
                on_error="#601410",
            ),
            use_material3=True,
            visual_density=ft.ThemeVisualDensity.COMFORTABLE,
        )
        page.theme_mode = ft.ThemeMode.DARK if dark else ft.ThemeMode.LIGHT
        page.update()

    set_theme(False)

    current_tab = 0
    page_route = "/home"

    def show_snack(msg, color="#6750A4"):
        page.snack_bar = ft.SnackBar(
            ft.Text(msg, color=ft.Colors.WHITE, size=14, weight=ft.FontWeight.W_500),
            bgcolor=color,
            duration=2000,
            behavior=ft.SnackBarBehavior.FLOATING,
            shape=ft.RoundedRectangleBorder(12),
            margin=ft.margin.only(bottom=80, left=16, right=16),
        )
        page.snack_bar.open = True
        page.update()

    def stat_card(label, value, icon_name, color):
        return ft.Container(
            content=ft.Column(
                [
                    ft.Container(
                        content=ft.Icon(icon_name, size=28, color=ft.Colors.WHITE),
                        bgcolor=color,
                        width=48,
                        height=48,
                        border_radius=24,
                        alignment=ft.alignment.center,
                    ),
                    ft.Container(height=8),
                    ft.Text(value, size=28, weight=ft.FontWeight.BOLD),
                    ft.Text(label, size=12, color=ft.Colors.GREY_400 if is_dark else ft.Colors.GREY_600, weight=ft.FontWeight.W_500),
                ],
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                spacing=0,
            ),
            padding=ft.padding.all(16),
            expand=True,
        )

    def menu_card(label, icon_name, color, on_click):
        return ft.Container(
            content=ft.Row(
                [
                    ft.Container(
                        content=ft.Icon(icon_name, size=22, color=ft.Colors.WHITE),
                        bgcolor=color,
                        width=40,
                        height=40,
                        border_radius=12,
                        alignment=ft.alignment.center,
                    ),
                    ft.Container(width=16),
                    ft.Text(label, size=15, weight=ft.FontWeight.W_500, expand=True),
                    ft.Icon(ft.Icons.CHEVRON_RIGHT, size=20, color=ft.Colors.GREY_400 if is_dark else ft.Colors.GREY_500),
                ],
                alignment=ft.MainAxisAlignment.CENTER,
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
            ),
            padding=ft.padding.symmetric(horizontal=16, vertical=14),
            border_radius=14,
            bgcolor=ft.Colors.with_opacity(0.05, ft.Colors.WHITE if is_dark else ft.Colors.BLACK),
            ink=True,
            on_click=on_click,
        )

    def section_title(text):
        return ft.Text(text, size=13, weight=ft.FontWeight.W_600, color=ft.Colors.GREY_400 if is_dark else ft.Colors.GREY_600)

    def build_home():
        data = get_study_data(psw, DATA_DIR)
        notes = get_private_notes(psw2, DATA_DIR)
        study_entries = data.count("your subject is") if data else 0
        note_entries = notes.count("you notes is here") if notes else 0

        header = ft.Container(
            content=ft.Column(
                [
                    ft.Container(height=20),
                    ft.Row(
                        [
                            ft.Container(expand=True),
                            ft.IconButton(
                                icon=ft.Icons.DARK_MODE if not is_dark else ft.Icons.LIGHT_MODE,
                                on_click=lambda _: set_theme(not is_dark),
                                icon_size=22,
                                style=ft.ButtonStyle(
                                    shape=ft.RoundedRectangleBorder(10),
                                    bgcolor=ft.Colors.with_opacity(0.08, ft.Colors.WHITE if is_dark else ft.Colors.BLACK),
                                ),
                            ),
                        ]
                    ),
                    ft.Container(height=20),
                    ft.Container(
                        content=ft.Column(
                            [
                                ft.Icon(ft.Icons.MENU_BOOK, size=56, color=ft.Colors.WHITE),
                                ft.Container(height=8),
                                ft.Text("Study Tracker", size=24, weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE),
                                ft.Text("Track your study progress", size=13, color=ft.Colors.with_opacity(0.8, ft.Colors.WHITE)),
                            ],
                            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                        ),
                        alignment=ft.alignment.center,
                    ),
                ]
            ),
            gradient=ft.LinearGradient(
                begin=ft.alignment.top_left,
                end=ft.alignment.bottom_right,
                colors=["#9D7CD8", "#6750A4", "#4F378B"],
            ),
            border_radius=ft.border_radius.only(bottom_left=28, bottom_right=28),
            padding=ft.padding.only(left=20, right=20, bottom=36),
        )

        stats_row = ft.Container(
            content=ft.Row(
                [
                    stat_card("Study Entries", str(study_entries), ft.Icons.BOOK, "#7C4DFF"),
                    ft.Container(width=12),
                    stat_card("Private Notes", str(note_entries), ft.Icons.LOCK, "#FF6D00"),
                ],
                spacing=0,
            ),
            margin=ft.margin.only(left=16, right=16, top=-24),
            padding=ft.padding.all(16),
            border_radius=16,
            bgcolor=ft.Colors.SURFACE_CONTAINER if is_dark else ft.Colors.WHITE,
            shadow=ft.BoxShadow(
                blur_radius=20,
                color=ft.Colors.with_opacity(0.08, ft.Colors.BLACK),
                offset=ft.Offset(0, 4),
            ),
        )

        actions = ft.Container(
            content=ft.Column(
                [
                    ft.Container(height=8),
                    section_title("QUICK ACTIONS"),
                    ft.Container(height=8),
                    menu_card("Add Study Record", ft.Icons.ADD_CIRCLE_OUTLINE, "#7C4DFF", lambda _: nav_to(1)),
                    ft.Container(height=6),
                    menu_card("View Records", ft.Icons.LIST_ALT_ROUNDED, "#6750A4", lambda _: nav_to(2)),
                    ft.Container(height=6),
                    menu_card("Private Notes", ft.Icons.STICKY_NOTE_2_ROUNDED, "#FF6D00", lambda _: nav_to(3)),
                    ft.Container(height=6),
                    menu_card("Settings", ft.Icons.SETTINGS_ROUNDED, "#546E7A", lambda _: nav_to(4)),
                ],
                spacing=0,
            ),
            padding=ft.padding.all(16),
        )

        return ft.Container(
            content=ft.Column(
                [header, stats_row, ft.Column([actions], scroll=ft.ScrollMode.AUTO, expand=True)],
                spacing=0,
            ),
            expand=True,
        )

    def build_add_study():
        subj = ft.Ref[ft.TextField]()
        time_f = ft.Ref[ft.TextField]()
        dt_f = ft.Ref[ft.TextField]()
        desc = ft.Ref[ft.TextField]()
        loading = ft.Ref[ft.ProgressBar]()

        def submit(e):
            if not subj.current.value or not time_f.current.value:
                show_snack("Subject and time are required!", "#B3261E")
                return
            loading.current.visible = True
            page.update()
            add_study_data(
                subj.current.value.strip(),
                time_f.current.value.strip(),
                dt_f.current.value or date.today().isoformat(),
                desc.current.value.strip() or "",
                DATA_DIR,
            )
            loading.current.visible = False
            for ref in (subj, time_f, desc):
                ref.current.value = ""
            dt_f.current.value = date.today().isoformat()
            show_snack("Study record saved!")
            page.update()

        return ft.Container(
            content=ft.Column(
                [
                    ft.Container(
                        content=ft.Row(
                            [
                                ft.Container(
                                    content=ft.Icon(ft.Icons.POST_ADD, size=28, color=ft.Colors.WHITE),
                                    bgcolor="#7C4DFF", width=44, height=44, border_radius=14, alignment=ft.alignment.center,
                                ),
                                ft.Container(width=14),
                                ft.Text("Add Study Record", size=20, weight=ft.FontWeight.BOLD),
                            ],
                            vertical_alignment=ft.CrossAxisAlignment.CENTER,
                        ),
                        padding=ft.padding.only(top=24, bottom=20, left=4),
                    ),
                    ft.Container(
                        content=ft.Column(
                            [
                                ft.TextField(ref=subj, label="Subject", hint_text="e.g. Mathematics", prefix_icon=ft.Icons.SUBJECT, border_radius=12, filled=True, border=ft.InputBorder.NONE, filled_color=ft.Colors.with_opacity(0.06, ft.Colors.WHITE if is_dark else ft.Colors.BLACK)),
                                ft.Container(height=4),
                                ft.TextField(ref=time_f, label="Study Time", hint_text="e.g. 2 hours", prefix_icon=ft.Icons.TIMER, border_radius=12, filled=True, border=ft.InputBorder.NONE, filled_color=ft.Colors.with_opacity(0.06, ft.Colors.WHITE if is_dark else ft.Colors.BLACK)),
                                ft.Container(height=4),
                                ft.TextField(ref=dt_f, label="Date", hint_text="YYYY-MM-DD", prefix_icon=ft.Icons.CALENDAR_TODAY, value=date.today().isoformat(), border_radius=12, filled=True, border=ft.InputBorder.NONE, filled_color=ft.Colors.with_opacity(0.06, ft.Colors.WHITE if is_dark else ft.Colors.BLACK)),
                                ft.Container(height=4),
                                ft.TextField(ref=desc, label="Description", hint_text="What did you study?", prefix_icon=ft.Icons.DESCRIPTION, multiline=True, min_lines=2, max_lines=4, border_radius=12, filled=True, border=ft.InputBorder.NONE, filled_color=ft.Colors.with_opacity(0.06, ft.Colors.WHITE if is_dark else ft.Colors.BLACK)),
                                ft.Container(height=8),
                                ft.ProgressBar(ref=loading, visible=False, color="#7C4DFF", bgcolor=ft.Colors.with_opacity(0.12, "#7C4DFF")),
                                ft.Container(height=8),
                                ft.FilledButton(
                                    "Save Record",
                                    icon=ft.Icons.SAVE_ROUNDED,
                                    on_click=submit,
                                    height=50,
                                    style=ft.ButtonStyle(
                                        shape=ft.RoundedRectangleBorder(14),
                                        bgcolor="#7C4DFF",
                                        color=ft.Colors.WHITE,
                                        elevation=ft.padding.all(0),
                                    ),
                                ),
                            ],
                            spacing=0,
                        ),
                        padding=ft.padding.all(16),
                        border_radius=16,
                        bgcolor=ft.Colors.SURFACE_CONTAINER if is_dark else ft.Colors.WHITE,
                        shadow=ft.BoxShadow(blur_radius=16, color=ft.Colors.with_opacity(0.06, ft.Colors.BLACK), offset=ft.Offset(0, 2)),
                    ),
                ],
                spacing=0,
            ),
            padding=ft.padding.symmetric(horizontal=16),
            expand=True,
        )

    def build_records():
        pw = ft.Ref[ft.TextField]()
        output = ft.Ref[ft.Column]()
        loading = ft.Ref[ft.ProgressBar]()

        def view(e):
            if not pw.current.value:
                show_snack("Enter the password!", "#B3261E")
                return
            loading.current.visible = True
            page.update()
            data = get_study_data(pw.current.value, DATA_DIR)
            loading.current.visible = False
            if data is None:
                show_snack("Wrong password!", "#B3261E")
                return
            output.current.controls.clear()
            entries = [l.strip() for l in data.strip().split("\n") if l.strip()]
            if not entries:
                output.current.controls.append(ft.Text("No study records yet.", italic=True, color=ft.Colors.GREY_400 if is_dark else ft.Colors.GREY_600, size=14))
            else:
                for i, line in enumerate(entries):
                    output.current.controls.append(
                        ft.Container(
                            content=ft.Column(
                                [
                                    ft.Row(
                                        [
                                            ft.Container(
                                                content=ft.Text(str(i + 1), size=12, weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE),
                                                bgcolor="#7C4DFF", width=26, height=26, border_radius=13, alignment=ft.alignment.center,
                                            ),
                                            ft.Container(width=12),
                                            ft.Text(line, size=13, expand=True),
                                        ],
                                        vertical_alignment=ft.CrossAxisAlignment.START,
                                    ),
                                ]
                            ),
                            padding=ft.padding.all(14),
                            border_radius=12,
                            bgcolor=ft.Colors.with_opacity(0.04, ft.Colors.WHITE if is_dark else ft.Colors.BLACK),
                            margin=ft.margin.symmetric(vertical=3),
                        )
                    )
            page.update()

        return ft.Container(
            content=ft.Column(
                [
                    ft.Container(
                        content=ft.Row(
                            [
                                ft.Container(
                                    content=ft.Icon(ft.Icons.LIST_ALT_ROUNDED, size=28, color=ft.Colors.WHITE),
                                    bgcolor="#6750A4", width=44, height=44, border_radius=14, alignment=ft.alignment.center,
                                ),
                                ft.Container(width=14),
                                ft.Text("Study Records", size=20, weight=ft.FontWeight.BOLD),
                            ],
                            vertical_alignment=ft.CrossAxisAlignment.CENTER,
                        ),
                        padding=ft.padding.only(top=24, bottom=20, left=4),
                    ),
                    ft.Container(
                        content=ft.Column(
                            [
                                ft.TextField(ref=pw, label="Password", password=True, can_reveal_password=True, prefix_icon=ft.Icons.LOCK_OUTLINE, border_radius=12, filled=True, border=ft.InputBorder.NONE, filled_color=ft.Colors.with_opacity(0.06, ft.Colors.WHITE if is_dark else ft.Colors.BLACK)),
                                ft.Container(height=12),
                                ft.FilledButton(
                                    "View Records",
                                    icon=ft.Icons.VISIBILITY_ROUNDED,
                                    on_click=view,
                                    height=50,
                                    style=ft.ButtonStyle(
                                        shape=ft.RoundedRectangleBorder(14),
                                        bgcolor="#6750A4",
                                        color=ft.Colors.WHITE,
                                        elevation=ft.padding.all(0),
                                    ),
                                ),
                                ft.ProgressBar(ref=loading, visible=False, color="#6750A4", bgcolor=ft.Colors.with_opacity(0.12, "#6750A4")),
                                ft.Container(height=8),
                            ],
                            spacing=0,
                        ),
                        padding=ft.padding.all(16),
                        border_radius=16,
                        bgcolor=ft.Colors.SURFACE_CONTAINER if is_dark else ft.Colors.WHITE,
                        shadow=ft.BoxShadow(blur_radius=16, color=ft.Colors.with_opacity(0.06, ft.Colors.BLACK), offset=ft.Offset(0, 2)),
                    ),
                    ft.Container(height=8),
                    ft.Column(ref=output, spacing=4, scroll=ft.ScrollMode.AUTO, expand=True),
                ],
                spacing=0,
            ),
            padding=ft.padding.symmetric(horizontal=16),
            expand=True,
        )

    def build_notes():
        note_text = ft.Ref[ft.TextField]()
        ndate = ft.Ref[ft.TextField]()
        read_pw = ft.Ref[ft.TextField]()
        read_output = ft.Ref[ft.Column]()
        write_loading = ft.Ref[ft.ProgressBar]()
        read_loading = ft.Ref[ft.ProgressBar]()

        def save_note(e):
            if not note_text.current.value:
                show_snack("Note text is required!", "#B3261E")
                return
            write_loading.current.visible = True
            page.update()
            write_private_note(
                note_text.current.value.strip(),
                ndate.current.value or date.today().isoformat(),
                DATA_DIR,
            )
            write_loading.current.visible = False
            note_text.current.value = ""
            ndate.current.value = date.today().isoformat()
            show_snack("Private note saved!")
            page.update()

        def read_notes(e):
            if not read_pw.current.value:
                show_snack("Enter the password!", "#B3261E")
                return
            read_loading.current.visible = True
            page.update()
            data = get_private_notes(read_pw.current.value, DATA_DIR)
            read_loading.current.visible = False
            if data is None:
                show_snack("Wrong password!", "#B3261E")
                return
            read_output.current.controls.clear()
            entries = [l.strip() for l in data.strip().split("\n") if l.strip()]
            if not entries:
                read_output.current.controls.append(ft.Text("No private notes yet.", italic=True, color=ft.Colors.GREY_400 if is_dark else ft.Colors.GREY_600, size=14))
            else:
                for i, line in enumerate(entries):
                    read_output.current.controls.append(
                        ft.Container(
                            content=ft.Row(
                                [
                                    ft.Container(
                                        content=ft.Text(str(i + 1), size=12, weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE),
                                        bgcolor="#FF6D00", width=26, height=26, border_radius=13, alignment=ft.alignment.center,
                                    ),
                                    ft.Container(width=12),
                                    ft.Text(line, size=13, expand=True),
                                ],
                                vertical_alignment=ft.CrossAxisAlignment.START,
                            ),
                            padding=ft.padding.all(14),
                            border_radius=12,
                            bgcolor=ft.Colors.with_opacity(0.04, ft.Colors.WHITE if is_dark else ft.Colors.BLACK),
                            margin=ft.margin.symmetric(vertical=3),
                        )
                    )
            page.update()

        tabs = ft.Tabs(
            selected_index=0,
            animation_duration=300,
            divider_color=ft.Colors.TRANSPARENT,
            indicator_color="#FF6D00",
            label_color="#FF6D00",
            unselected_label_color=ft.Colors.GREY_400 if is_dark else ft.Colors.GREY_600,
            tabs=[
                ft.Tab(
                    text="Write",
                    icon=ft.Icons.EDIT_NOTE_ROUNDED,
                    content=ft.Container(
                        content=ft.Column(
                            [
                                ft.TextField(ref=ndate, label="Date", prefix_icon=ft.Icons.CALENDAR_TODAY, value=date.today().isoformat(), border_radius=12, filled=True, border=ft.InputBorder.NONE, filled_color=ft.Colors.with_opacity(0.06, ft.Colors.WHITE if is_dark else ft.Colors.BLACK)),
                                ft.Container(height=8),
                                ft.TextField(ref=note_text, label="Your Private Note", multiline=True, min_lines=4, max_lines=8, prefix_icon=ft.Icons.LOCK_OUTLINE, border_radius=12, filled=True, border=ft.InputBorder.NONE, filled_color=ft.Colors.with_opacity(0.06, ft.Colors.WHITE if is_dark else ft.Colors.BLACK)),
                                ft.Container(height=8),
                                ft.FilledButton(
                                    "Save Note",
                                    icon=ft.Icons.SAVE_ROUNDED,
                                    on_click=save_note,
                                    height=50,
                                    style=ft.ButtonStyle(
                                        shape=ft.RoundedRectangleBorder(14),
                                        bgcolor="#FF6D00",
                                        color=ft.Colors.WHITE,
                                        elevation=ft.padding.all(0),
                                    ),
                                ),
                                ft.ProgressBar(ref=write_loading, visible=False, color="#FF6D00", bgcolor=ft.Colors.with_opacity(0.12, "#FF6D00")),
                            ],
                            spacing=0,
                        ),
                        padding=ft.padding.only(top=16),
                    ),
                ),
                ft.Tab(
                    text="Read",
                    icon=ft.Icons.VISIBILITY_ROUNDED,
                    content=ft.Container(
                        content=ft.Column(
                            [
                                ft.TextField(ref=read_pw, label="Password", password=True, can_reveal_password=True, prefix_icon=ft.Icons.LOCK_OUTLINE, border_radius=12, filled=True, border=ft.InputBorder.NONE, filled_color=ft.Colors.with_opacity(0.06, ft.Colors.WHITE if is_dark else ft.Colors.BLACK)),
                                ft.Container(height=12),
                                ft.FilledButton(
                                    "Read Notes",
                                    icon=ft.Icons.VISIBILITY_ROUNDED,
                                    on_click=read_notes,
                                    height=50,
                                    style=ft.ButtonStyle(
                                        shape=ft.RoundedRectangleBorder(14),
                                        bgcolor="#FF6D00",
                                        color=ft.Colors.WHITE,
                                        elevation=ft.padding.all(0),
                                    ),
                                ),
                                ft.ProgressBar(ref=read_loading, visible=False, color="#FF6D00", bgcolor=ft.Colors.with_opacity(0.12, "#FF6D00")),
                                ft.Container(height=8),
                                ft.Column(ref=read_output, spacing=4, scroll=ft.ScrollMode.AUTO, expand=True),
                            ],
                            spacing=0,
                        ),
                        padding=ft.padding.only(top=16),
                    ),
                ),
            ],
            expand=True,
        )

        return ft.Container(
            content=ft.Column(
                [
                    ft.Container(
                        content=ft.Row(
                            [
                                ft.Container(
                                    content=ft.Icon(ft.Icons.STICKY_NOTE_2_ROUNDED, size=28, color=ft.Colors.WHITE),
                                    bgcolor="#FF6D00", width=44, height=44, border_radius=14, alignment=ft.alignment.center,
                                ),
                                ft.Container(width=14),
                                ft.Text("Private Notes", size=20, weight=ft.FontWeight.BOLD),
                            ],
                            vertical_alignment=ft.CrossAxisAlignment.CENTER,
                        ),
                        padding=ft.padding.only(top=24, bottom=8, left=4),
                    ),
                    tabs,
                ],
                spacing=0,
            ),
            padding=ft.padding.symmetric(horizontal=16),
            expand=True,
        )

    def build_settings():
        def show_terms(e):
            page.dialog = ft.AlertDialog(
                title=ft.Text("Terms & Policy", weight=ft.FontWeight.BOLD),
                content=ft.Text(
                    "TO USE THIS CHOOSE THE OPTION BY ENTERING 1 or 2 or 3 or 4 or 5 or 6 . "
                    "IN FIRST ENTERING CASE , ITS USE IS TO STORE YOUR STUDY TIME & SO YOU CAN "
                    "TRACE YOUR PROGRESS , AND ALSO KEEPS YOUR PRIVATE NOTES SAFE , IT IS READ "
                    "BY ONLY USING THE CORRECT PASSWORDS.\n\n"
                    "Your data is stored locally in text files on your device.",
                    size=13,
                ),
                shape=ft.RoundedRectangleBorder(16),
                actions=[ft.TextButton("Close", on_click=lambda _: close_dlg())],
            )
            page.dialog.open = True
            page.update()

        def close_dlg():
            page.dialog.open = False
            page.update()

        return ft.Container(
            content=ft.Column(
                [
                    ft.Container(
                        content=ft.Row(
                            [
                                ft.Container(
                                    content=ft.Icon(ft.Icons.SETTINGS_ROUNDED, size=28, color=ft.Colors.WHITE),
                                    bgcolor="#546E7A", width=44, height=44, border_radius=14, alignment=ft.alignment.center,
                                ),
                                ft.Container(width=14),
                                ft.Text("Settings", size=20, weight=ft.FontWeight.BOLD),
                            ],
                            vertical_alignment=ft.CrossAxisAlignment.CENTER,
                        ),
                        padding=ft.padding.only(top=24, bottom=20, left=4),
                    ),
                    ft.Container(
                        content=ft.Column(
                            [
                                ft.ListTile(
                                    leading=ft.Container(
                                        content=ft.Icon(ft.Icons.DARK_MODE, size=22, color="#546E7A"),
                                        bgcolor=ft.Colors.with_opacity(0.1, "#546E7A"), width=40, height=40, border_radius=12, alignment=ft.alignment.center,
                                    ),
                                    title=ft.Text("Dark Mode", size=15, weight=ft.FontWeight.W_500),
                                    trailing=ft.Switch(value=is_dark, active_color="#6750A4", on_change=lambda e: set_theme(e.control.value)),
                                ),
                                ft.Divider(height=1, color=ft.Colors.with_opacity(0.08, ft.Colors.WHITE if is_dark else ft.Colors.BLACK)),
                                ft.ListTile(
                                    leading=ft.Container(
                                        content=ft.Icon(ft.Icons.DESCRIPTION_ROUNDED, size=22, color="#546E7A"),
                                        bgcolor=ft.Colors.with_opacity(0.1, "#546E7A"), width=40, height=40, border_radius=12, alignment=ft.alignment.center,
                                    ),
                                    title=ft.Text("Terms & Policy", size=15, weight=ft.FontWeight.W_500),
                                    trailing=ft.Icon(ft.Icons.CHEVRON_RIGHT, size=20, color=ft.Colors.GREY_400),
                                    on_click=show_terms,
                                ),
                                ft.Divider(height=1, color=ft.Colors.with_opacity(0.08, ft.Colors.WHITE if is_dark else ft.Colors.BLACK)),
                                ft.ListTile(
                                    leading=ft.Container(
                                        content=ft.Icon(ft.Icons.INFO_OUTLINE, size=22, color="#546E7A"),
                                        bgcolor=ft.Colors.with_opacity(0.1, "#546E7A"), width=40, height=40, border_radius=12, alignment=ft.alignment.center,
                                    ),
                                    title=ft.Text("About", size=15, weight=ft.FontWeight.W_500),
                                    subtitle=ft.Text("Study Tracker v1.0", size=12, color=ft.Colors.GREY_400 if is_dark else ft.Colors.GREY_600),
                                ),
                            ],
                            spacing=0,
                        ),
                        padding=ft.padding.all(6),
                        border_radius=16,
                        bgcolor=ft.Colors.SURFACE_CONTAINER if is_dark else ft.Colors.WHITE,
                        shadow=ft.BoxShadow(blur_radius=16, color=ft.Colors.with_opacity(0.06, ft.Colors.BLACK), offset=ft.Offset(0, 2)),
                    ),
                    ft.Container(expand=True),
                    ft.Container(
                        content=ft.Column(
                            [
                                ft.Text("Made by SHIVAM", weight=ft.FontWeight.BOLD, size=15),
                                ft.Container(height=4),
                                ft.Text("MADE BY HEART", italic=True, size=12, color=ft.Colors.GREY_400 if is_dark else ft.Colors.GREY_500),
                            ],
                            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                        ),
                        padding=ft.padding.only(bottom=24),
                    ),
                ],
                spacing=0,
                horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
            ),
            padding=ft.padding.symmetric(horizontal=16),
            expand=True,
        )

    views = [build_home, build_add_study, build_records, build_notes, build_settings]
    titles = ["Home", "Add", "Records", "Notes", "Settings"]
    icons = [ft.Icons.HOME_ROUNDED, ft.Icons.ADD_CIRCLE_OUTLINE, ft.Icons.LIST_ALT_ROUNDED, ft.Icons.STICKY_NOTE_2_ROUNDED, ft.Icons.SETTINGS_ROUNDED]

    content_area = ft.Container(expand=True)

    def nav_to(index):
        nonlocal current_tab
        current_tab = index
        page.navigation_bar.selected_index = index
        content_area.content = views[index]()
        content_area.opacity = 0
        page.update()
        content_area.opacity = 1
        page.update()

    def on_nav_change(e):
        nav_to(e.control.selected_index)

    page.navigation_bar = ft.NavigationBar(
        destinations=[
            ft.NavigationBarDestination(icon=icons[i], selected_icon=icons[i], label=titles[i]) for i in range(5)
        ],
        on_change=on_nav_change,
        selected_index=0,
        bgcolor=ft.Colors.SURFACE_CONTAINER if is_dark else ft.Colors.WHITE,
        shadow_color=ft.Colors.with_opacity(0.1, ft.Colors.BLACK),
        elevation=8,
    )

    page.add(content_area)
    nav_to(0)

if __name__ == "__main__":
    ft.app(target=main)
