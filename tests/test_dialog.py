"""Check resizing in the SMILES editor."""

import tkinter as tk
from types import SimpleNamespace

import pytest
import seamm
import seamm_widgets as sw

from from_smiles_step import TkFromSMILES


def test_input_expands_with_dialog(monkeypatch):
    try:
        root = tk.Tk()
    except tk.TclError as exc:
        pytest.skip(str(exc))

    try:
        frame = tk.Frame(root)
        frame.pack(fill="both", expand=True)
        monkeypatch.setattr(seamm.TkNode, "create_dialog", lambda self, title: frame)

        class Parameter:
            def widget(self, parent, **kwargs):
                return sw.LabeledCombobox(parent, labeltext="Input:", **kwargs)

        keys = (
            "notation",
            "smiles string",
            "smiles flavor",
            "structure handling",
            "system name",
            "configuration name",
        )
        editor = TkFromSMILES.__new__(TkFromSMILES)
        editor.node = SimpleNamespace(parameters={key: Parameter() for key in keys})
        editor._widget = {}
        editor.create_dialog()
        root.update()
        field = editor["smiles string"].combobox
        width = field.winfo_width()
        root.geometry(f"{root.winfo_width() + 200}x{root.winfo_height()}")
        root.update()
        assert field.winfo_width() > width
    finally:
        root.destroy()
