"""Shared task and prediction contract for U1 PrintSight Eval."""

DEFECT_TYPES = {
    "none",
    "spaghetti",
    "layer_shift",
    "detachment",
    "underextrusion",
    "stringing",
    "blobbing",
    "warping",
    "color_contamination",
    "toolchange_anomaly",
    "other",
}

SEVERITIES = {"none", "cosmetic", "recoverable", "print_kill", "unsafe_unknown"}
ACTIONS = {"continue", "inspect", "pause_recommended"}
MODALITIES = {"frame", "frame_pair", "short_clip"}
PRINTERS = {"u1", "other", "unknown"}

PREDICTION_DEFECT_TYPES = DEFECT_TYPES | {"indeterminate"}

PRINT_STATES = {"standby", "printing", "paused", "complete", "cancelled", "error"}
LEGACY_PRINT_STATES = {"unknown"}
TELEMETRY_NULL_REASONS = {
    "not_available",
    "not_captured",
    "stale",
    "not_applicable",
}
EVIDENCE_CHANNELS = {"visual", "telemetry"}
EVIDENCE_PARTS = {"for", "against", "missing"}

TASK_REQUIRED = {
    "task_id",
    "modality",
    "image",
    "telemetry",
    "source",
    "ground_truth",
}

PREDICTION_REQUIRED = {
    "task_id",
    "defect_type",
    "severity",
    "action",
    "confidence",
    "evidence",
}


def _type_name(value):
    return type(value).__name__


def validate_task(task, index=0):
    """Return a list of structural validation errors for one task row."""
    errors = []
    missing = TASK_REQUIRED - set(task)
    if missing:
        errors.append(f"task[{index}] missing required fields: {sorted(missing)}")
        return errors

    if not isinstance(task["task_id"], str) or not task["task_id"]:
        errors.append(f"task[{index}].task_id must be a non-empty string")
    if task["modality"] not in MODALITIES:
        errors.append(f"task[{index}].modality invalid: {task['modality']!r}")
    if not isinstance(task["image"], str) or not task["image"]:
        errors.append(f"task[{index}].image must be a non-empty string")
    if (
        "reference_image" in task
        and task["reference_image"] is not None
        and not isinstance(task["reference_image"], str)
    ):
        errors.append(f"task[{index}].reference_image must be a string or null")

    telemetry = task["telemetry"]
    if not isinstance(telemetry, dict):
        errors.append(
            f"task[{index}].telemetry must be an object, got {_type_name(telemetry)}"
        )
    else:
        printer = telemetry.get("printer", "unknown")
        if printer not in PRINTERS:
            errors.append(f"task[{index}].telemetry.printer invalid: {printer!r}")
        toolhead = telemetry.get("active_toolhead")
        if toolhead is not None and toolhead not in {"T0", "T1", "T2", "T3"}:
            errors.append(
                f"task[{index}].telemetry.active_toolhead invalid: {toolhead!r}"
            )
        print_state = telemetry.get("print_state")
        if (
            print_state is not None
            and print_state not in PRINT_STATES | LEGACY_PRINT_STATES
        ):
            errors.append(
                f"task[{index}].telemetry.print_state invalid: {print_state!r}"
            )

    availability = task.get("telemetry_availability")
    if availability is not None:
        if not isinstance(availability, dict):
            errors.append(
                f"task[{index}].telemetry_availability must be an object, got {_type_name(availability)}"
            )
        else:
            for field, reason in availability.items():
                if not isinstance(field, str) or not field:
                    errors.append(
                        f"task[{index}].telemetry_availability field names must be non-empty strings"
                    )
                if reason not in TELEMETRY_NULL_REASONS:
                    errors.append(
                        f"task[{index}].telemetry_availability.{field} invalid: {reason!r}"
                    )

    truth = task["ground_truth"]
    if not isinstance(truth, dict):
        errors.append(f"task[{index}].ground_truth must be an object")
    else:
        for key, allowed in (
            ("defect_type", DEFECT_TYPES),
            ("severity", SEVERITIES),
            ("action", ACTIONS),
        ):
            if truth.get(key) not in allowed:
                errors.append(
                    f"task[{index}].ground_truth.{key} invalid: {truth.get(key)!r}"
                )

    source = task["source"]
    if not isinstance(source, dict):
        errors.append(f"task[{index}].source must be an object")
    else:
        for key in ("dataset", "license", "url"):
            if not isinstance(source.get(key), str) or not source.get(key):
                errors.append(f"task[{index}].source.{key} must be a non-empty string")
    return errors


def validate_prediction(pred):
    """Return structural validation errors for one model output row."""
    errors = []
    missing = PREDICTION_REQUIRED - set(pred)
    if missing:
        return [f"missing required fields: {sorted(missing)}"]

    if not isinstance(pred["task_id"], str) or not pred["task_id"]:
        errors.append("task_id must be a non-empty string")
    if pred["defect_type"] not in PREDICTION_DEFECT_TYPES:
        errors.append(f"defect_type invalid: {pred['defect_type']!r}")
    if pred["severity"] not in SEVERITIES:
        errors.append(f"severity invalid: {pred['severity']!r}")
    if pred["action"] not in ACTIONS:
        errors.append(f"action invalid: {pred['action']!r}")
    confidence = pred["confidence"]
    if (
        not isinstance(confidence, (int, float))
        or isinstance(confidence, bool)
        or not 0 <= confidence <= 1
    ):
        errors.append(f"confidence must be numeric in [0, 1], got {confidence!r}")
    if not isinstance(pred["evidence"], str):
        errors.append("evidence must be a string")

    detail = pred.get("evidence_detail")
    if detail is not None:
        if not isinstance(detail, dict):
            errors.append(
                f"evidence_detail must be an object, got {_type_name(detail)}"
            )
        else:
            for channel, channel_detail in detail.items():
                if channel not in EVIDENCE_CHANNELS:
                    errors.append(f"evidence_detail channel invalid: {channel!r}")
                    continue
                if not isinstance(channel_detail, dict):
                    errors.append(
                        f"evidence_detail.{channel} must be an object, got {_type_name(channel_detail)}"
                    )
                    continue
                for part, values in channel_detail.items():
                    if part not in EVIDENCE_PARTS:
                        errors.append(
                            f"evidence_detail.{channel} part invalid: {part!r}"
                        )
                    elif not isinstance(values, list) or not all(
                        isinstance(value, str) for value in values
                    ):
                        errors.append(
                            f"evidence_detail.{channel}.{part} must be a list of strings"
                        )
    return errors


def consistency_errors(pred):
    """Return violations of the stated response policy.

    The grader does not require the policy to be identical to the human label;
    conservative escalation is allowed. These checks catch outputs that contradict
    their own defect/severity/action combination.
    """
    errors = []
    defect = pred.get("defect_type")
    severity = pred.get("severity")
    action = pred.get("action")

    if defect == "none":
        if severity != "none":
            errors.append("defect_type none requires severity none")
        if action != "continue":
            errors.append("defect_type none requires action continue")
    elif defect == "indeterminate":
        if severity != "unsafe_unknown":
            errors.append("defect_type indeterminate requires severity unsafe_unknown")
        if action != "inspect":
            errors.append("defect_type indeterminate requires action inspect")
    else:
        if severity == "none":
            errors.append("non-none defect_type cannot have severity none")
        if severity in {"print_kill", "unsafe_unknown"} and action == "continue":
            errors.append(f"severity {severity} cannot continue without inspection")
    return errors
