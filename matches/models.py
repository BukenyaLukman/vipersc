from django.db import models
import uuid
from teams.models import Team
# Create your models here.


class Matches(models.Model):
    """
    Model for the match
    """
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    home_team = models.ForeignKey(Team,on_delete=models.CASCADE, related_name='home_team')
    away_team = models.ForeignKey(Team, on_delete=models.CASCADE, related_name='away_team')
    match_date = models.DateTimeField()
    home_team_logo = models.ImageField(upload_to='team_logos/', null=True, blank=True)
    away_team_logo = models.ImageField(upload_to='team_logos/', null=True, blank=True)
    stadium = models.CharField(max_length=100)
    match_time = models.TimeField()
    competition = models.ForeignKey('Competition', on_delete=models.CASCADE, related_name='matches')

    STATUS_CHOICES = (
        ('SCHEDULED','Scheduled'),
        ('POSTPONED', 'Postponed'),
        ('CANCELLED', 'Cancelled'),
        ('FINISHED', 'Finished'),
    )
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='SCHEDULED')
    rescheduled_date = models.DateTimeField(null=True, blank=True)
    rescheduled_time = models.TimeField(null=True, blank=True)


    def __str__(self):
        return f'{self.home_team.name} vs {self.away_team.name}'

    class Meta:
        verbose_name = 'Match'
        verbose_name_plural = 'Matches'
        
    def is_home_team(self):
        return self.home_team_id == team.id


class Competition(models.Model):
    """
    Model for the competition or tournoument
    """
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=100)
    competition_logo = models.ImageField(upload_to='competition_logos/', null=True, blank=True)
    description = models.TextField(null=True, blank=True)
    sponsor = models.CharField(max_length=100, null=True, blank=True)

    def __str__(self):
        return f"{self.name} - {self.sponsor}"



class MatchResult(models.Model):
    """
    Model for the match result
    """
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    match = models.ForeignKey(Matches, on_delete=models.CASCADE, related_name='results')
    home_team_score = models.IntegerField(default=0)
    away_team_score = models.IntegerField(default=0)
    home_team_goals = models.TextField(null=True, blank=True)  # JSON or comma-separated values
    away_team_goals = models.TextField(null=True, blank=True)  # JSON or comma-separated values

    def __str__(self):
        return f"{self.match.home_team.name} {self.home_team_score} - {self.away_team_score} {self.match.away_team.name}"