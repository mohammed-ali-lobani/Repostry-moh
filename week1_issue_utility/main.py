from issue_processor import IssueProcessor, IssueValidationError


def run():
    processor = IssueProcessor()

    try:
        processor.add_issue(1, "Login page timeout", "high", "open")
        processor.add_issue(2, "Typo in footer", "low", "closed")
        processor.add_issue(3, "Database connection drop", "high", "open")
        # تجربة إدخال خاطئ لاختبار Exceptions:
        processor.add_issue(4, "Hi", "urgent")
    except IssueValidationError as err:
        print(f"[Validation Error]: {err}")

    print("\n--- القضايا مرتبة حسب الأولوية ---")
    for issue in processor.sort_by_priority():
        print(issue)

    print("\n--- نتيجة البحث عن 'database' ---")
    print(processor.search_by_keyword("database"))

    print("\n--- ملخص الحالات ---")
    print(processor.get_summary())


if __name__ == "__main__":
    run()