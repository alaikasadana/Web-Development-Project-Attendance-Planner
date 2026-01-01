from django.test import SimpleTestCase
from django.urls import reverse

from .attendance import classes_you_can_miss, classes_you_must_attend


class AttendanceMathsTests(SimpleTestCase):
    def test_known_answers(self):
        self.assertEqual(classes_you_can_miss(40, 32, 75), 2)     # 32/42 = 76.2%, 32/43 = 74.4%
        self.assertEqual(classes_you_must_attend(40, 26, 75), 16)  # 42/56 = 75%

    def test_exactly_on_target(self):
        self.assertEqual(classes_you_can_miss(40, 30, 75), 0)
        self.assertEqual(classes_you_must_attend(40, 30, 75), 0)

    def test_full_attendance_target(self):
        self.assertIsNone(classes_you_must_attend(10, 9, 100))
        self.assertEqual(classes_you_must_attend(10, 10, 100), 0)

    def test_answers_match_counting_one_class_at_a_time(self):
        """Check the formulas against the slow, obvious way."""
        for target in (1, 33, 60, 75, 80, 99):
            for held in range(1, 41):
                for attended in range(held + 1):
                    n = 0
                    while (attended + n) * 100 < target * (held + n):
                        n += 1
                    self.assertEqual(classes_you_must_attend(held, attended, target), n)
                    if n == 0:
                        m = 0
                        while attended * 100 >= target * (held + m + 1):
                            m += 1
                        self.assertEqual(classes_you_can_miss(held, attended, target), m)


class PageTests(SimpleTestCase):
    url = "/"

    def add(self, **changes):
        data = {"name": "DBMS", "held": 40, "attended": 32, "target": 75, **changes}
        return self.client.post(self.url, data, follow=True)

    def test_empty_page(self):
        self.assertContains(self.client.get(self.url), "No subjects yet")

    def test_add_subject(self):
        self.assertContains(self.add(), "You can miss the next 2 classes")

    def test_attended_cannot_be_more_than_held(self):
        response = self.add(attended=41)
        self.assertContains(response, "Only 40 classes were held")
        self.assertContains(response, "No subjects yet")

    def test_remove_subject(self):
        self.add()
        response = self.client.post(reverse("planner:remove", args=[0]), follow=True)
        self.assertContains(response, "DBMS removed")
        self.assertContains(response, "No subjects yet")

    def test_remove_needs_post(self):
        self.assertEqual(self.client.get(reverse("planner:remove", args=[0])).status_code, 405)

    def test_subject_limit_with_longest_names(self):
        for _ in range(12):
            self.add(name="क" * 40)
        response = self.add()
        self.assertContains(response, "You can track 12 subjects")
        self.assertEqual(len(response.context["reports"]), 12)
