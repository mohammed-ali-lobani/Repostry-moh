class IssueValidationError(Exception):
    """استثناء مخصص عند إدخال بيانات قضية غير صالحة."""
    pass


class IssueProcessor:
    VALID_PRIORITIES = {"low", "medium", "high"}  # Set للتحقق السريع O(1)

    def __init__(self):
        self.issues = []  # List لتخزين القضايا كقواميس (Dictionaries)

    def add_issue(self, issue_id: int, title: str, priority: str, status: str = "open"):
        if not title or len(title.strip()) < 3:
            raise IssueValidationError("عنوان القضية يجب أن يكون 3 أحرف على الأقل.")
        if priority.lower() not in self.VALID_PRIORITIES:
            raise IssueValidationError(f"الأولوية غير صالحة: {priority}")

        issue = {
            "id": issue_id,
            "title": title.strip(),
            "priority": priority.lower(),
            "status": status.lower(),
        }
        self.issues.append(issue)
        return issue

    def search_by_keyword(self, keyword: str):
        """بحث خطي O(n) في عناوين القضايا."""
        keyword = keyword.lower()
        return [item for item in self.issues if keyword in item["title"].lower()]

    def sort_by_priority(self):
        """ترتيب القضايا حسب الأهمية O(n log n)."""
        order = {"high": 1, "medium": 2, "low": 3}
        return sorted(self.issues, key=lambda item: order[item["priority"]])

    def get_summary(self):
        """إحصاء عدد القضايا حسب الحالة."""
        summary = {}
        for item in self.issues:
            st = item["status"]
            summary[st] = summary.get(st, 0) + 1
        return summary