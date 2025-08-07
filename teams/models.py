from django.db import models
import uuid

# Create your models here.


class Team(models.Model):
    """
    Model for the team
    """
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=100)
    logo = models.ImageField(upload_to='team_logos/', null=True, blank=True)
    founded_date = models.DateField(null=True, blank=True)
    stadium = models.CharField(max_length=100, null=True, blank=True)
    coach = models.CharField(max_length=100, null=True, blank=True)
    captain = models.CharField(max_length=100, null=True, blank=True)
    description = models.TextField(null=True, blank=True)
    website = models.URLField(null=True, blank=True)

    class Meta:
        verbose_name = 'Team'
        verbose_name_plural = 'Teams'

    def __str__(self):
        return f"{self.name} - {self.coach}"

    


TEAM_CATEGORY_CHOICES = (
    ('U21', 'Under 21'),
    ('SENIOR', 'Senior'),
    ('U18', 'Under 18'),
    ('U16', 'Under 16'),
    ('Legends', 'Legends'),
    ('Team', 'Team'),
)
class TeamCategory(models.Model):
    """
    Model for the team category
    """
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.ForeignKey(Team, on_delete=models.CASCADE )
    category = models.CharField(max_length=50, choices=TEAM_CATEGORY_CHOICES, default='Team')

    class Meta:
        verbose_name = 'Team Category'
        verbose_name_plural = 'Team Categories'

    def __str__(self):
        return self.name