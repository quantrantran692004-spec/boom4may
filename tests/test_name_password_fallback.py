import io
import threading
import unittest
from types import SimpleNamespace
from unittest.mock import patch

from PIL import Image, ImageDraw

from amazon_android import account_flow as flow
from amazon_android.cloud import CloudPhone
from amazon_android.core import ToolError
from amazon_android.post_menu import AttemptDeadline, RegistrationState
from amazon_android.runner import AccountData, RunJob
from amazon_android.vision import ocr_nodes


def node(text, bounds, kind="android.widget.TextView", **attrs):
    return {"text": text, "bounds": bounds, "class": kind, **attrs}


def form(password="", *, name_field=True, password_field=True):
    nodes = [node("Mobile number", "[20,10][160,25]"),
             node("First and last name", "[20,45][160,60]")]
    if name_field:
        nodes.append(node("Example User", "[20,65][340,100]", "android.widget.EditText"))
    nodes.append(node("Password", "[20,110][110,125]"))
    if password_field:
        nodes.append(node(password, "[20,130][340,165]", "android.widget.EditText",
                          focused="true"))
    nodes.append(node("Continue", "[20,220][340,260]"))
    return nodes


class NamePasswordFallbackTests(unittest.TestCase):
    def setUp(self):
        self.phone = CloudPhone("127.0.0.1:5001")
        self.stop = threading.Event()
        self.deadline = AttemptDeadline(180)
        self.state = RegistrationState()
        self.job = RunJob(0, "batch", None, account=AccountData(
            "12025550123", "Example User", "Example456!", "https://example.com"))

    def test_recognizes_two_field_form_without_heading(self):
        self.assertEqual(flow.screen(form()), "CREATE_FORM")

    def test_b9_fills_only_the_matching_password_then_continues(self):
        blank, filled = form(), form(self.job.account.password)
        b9 = next(step.action for step in flow.build_common_steps(
            self.phone, lambda _: None, registration=self.state) if step.name.startswith("b9"))
        with patch.object(flow, "_registration_nodes", side_effect=[blank, blank, filled]), \
             patch.object(flow, "_check_summary"), \
             patch.object(flow, "_keyboard_visible", return_value=False), \
             patch.object(flow, "type_characters") as typing, \
             patch.object(flow, "_form_action", return_value=filled[-1]) as button, \
             patch.object(flow, "_tap_for_transition"), patch.object(flow, "_wait_screen"):
            b9(self.job, self.deadline, self.stop)
        typing.assert_called_once_with(self.phone, self.job.account.password, self.deadline, self.stop)
        self.assertEqual(button.call_args.args[3]["bounds"], "[20,130][340,165]")

    def test_missing_or_uncertain_password_never_types_or_submits(self):
        for nodes, state in ((form(password_field=False), RegistrationState()),
                             (form("partial"), RegistrationState()),
                             (form(), RegistrationState(name_password_input="attempted")),
                             (form(name_field=False), RegistrationState())):
            with self.subTest(nodes=nodes, state=state), \
                 patch.object(flow, "type_characters") as typing:
                with self.assertRaises(ToolError):
                    flow._type_optional_password(self.phone, self.job.account.password,
                                                 self.deadline, self.stop, nodes=nodes, state=state)
                typing.assert_not_called()

    def test_interrupted_typing_is_not_repeated_on_resume(self):
        with patch.object(flow, "type_characters", side_effect=ToolError("interrupted")):
            with self.assertRaises(ToolError):
                flow._type_optional_password(self.phone, self.job.account.password,
                                             self.deadline, self.stop, nodes=form(), state=self.state)
        with patch.object(flow, "type_characters") as typing:
            with self.assertRaises(ToolError):
                flow._type_optional_password(self.phone, self.job.account.password,
                                             self.deadline, self.stop, nodes=form(), state=self.state)
            typing.assert_not_called()

    def test_ocr_finds_both_individually_labeled_fields(self):
        image = Image.new("RGB", (360, 500), "white")
        draw = ImageDraw.Draw(image)
        for box in ((15, 140, 345, 180), (15, 230, 345, 270)):
            draw.rounded_rectangle(box, radius=8, outline="#999999")
            draw.line((box[2], box[1] + 8, box[2], box[3] - 8), fill="#eeeeee")
        labels = [("First and last name", (25, 110, 180, 125)),
                  ("Password", (25, 200, 100, 215))]
        result = SimpleNamespace(boxes=[[(x1, y1), (x2, y1), (x2, y2), (x1, y2)]
                                        for _, (x1, y1, x2, y2) in labels],
                                 txts=[text for text, _ in labels], scores=[0.99, 0.99])
        buffer = io.BytesIO()
        image.save(buffer, format="PNG")
        with patch("amazon_android.vision._engine", return_value=lambda _: result):
            nodes = ocr_nodes(buffer.getvalue())
        self.assertEqual({n.get("vision-field-kind") for n in nodes if n.get("vision-field-kind")},
                         {"name", "password"})


if __name__ == "__main__":
    unittest.main()
