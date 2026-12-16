from typing import Literal
from django_components import register
from ....utils.govuk_helper import label_class_from_size
from ..base.base_component import PLOSBaseComponent


@register("plos_file_upload_improved")
class FileUploadImproved(PLOSBaseComponent):
    """
    File upload component with drag-and-drop support.
    """

    template_name = "file_upload_improved.html"

    def get_context_data(  # noqa: D102
        self,
        field_id: str,
        name: str,
        label: str,
        label_size: Literal["small", "medium", "large"] = "small",
        hint: str | None = None,  # None = not shown
        multiple: bool = True,  # True = allow multiple file selection
        accept: str | None = None,  # None = any file type
        disabled: bool = False,  # False = enabled
        errors: list[str] | None = None,  # None = no errors shown
    ):
        return {
            "field_id": field_id,
            "name": name,
            "label": label,
            "hint": hint,
            "multiple": multiple,
            "accept": accept,
            "disabled": disabled,
            "errors": errors or [],
            "label_class": label_class_from_size(label_size),
        }
