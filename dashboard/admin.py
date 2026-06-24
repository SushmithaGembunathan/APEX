from django.contrib import admin

from .models import (
    Achievement,
    Circuit,
    CloudTopic,
    DailyTask,
    DSAProgress,
    JournalEntry,
    ProjectTracker,
    Streak,
)

admin.site.register(DSAProgress)
admin.site.register(CloudTopic)
admin.site.register(ProjectTracker)
admin.site.register(JournalEntry)
admin.site.register(DailyTask)
admin.site.register(Streak)
admin.site.register(Circuit)
admin.site.register(Achievement)
