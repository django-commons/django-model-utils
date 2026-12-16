from __future__ import annotations

from django.core.exceptions import ImproperlyConfigured
from django.db import models
from django.test import TestCase

from model_utils.managers import QueryManager
from model_utils.models import StatusModel
from tests.models import StatusManagerAdded, StatusNamedChoices


class StatusManagerAddedTests(TestCase):
    def test_manager_available(self) -> None:
        self.assertTrue(isinstance(StatusManagerAdded.active, QueryManager))

    def test_managers_use_named_choices(self) -> None:
        draft = StatusNamedChoices.objects.create()
        published = StatusNamedChoices.objects.create(status=StatusNamedChoices.State.PUBLISHED)

        self.assertEqual(StatusNamedChoices.draft.get(), draft)
        self.assertEqual(StatusNamedChoices.published.get(), published)

    def test_conflict_error(self) -> None:
        with self.assertRaises(ImproperlyConfigured):
            class ErrorModel(StatusModel):
                STATUS = (
                    ('active', 'Is Active'),
                    ('deleted', 'Is Deleted'),
                )
                active = models.BooleanField()
