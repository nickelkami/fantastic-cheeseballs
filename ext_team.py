class ExtTeam:
    def __init__(self, espn_team):
        # preexisting values
        self.espn_team = espn_team
        self.wins = espn_team.wins
        self.losses = espn_team.losses
        self.points = espn_team.points_for

        self.existing_wins_vs = {}
        self.existing_losses_vs = {}
        
        # sim specific variables
        self.final_wins = espn_team.wins
        self.final_losses = espn_team.losses
        self.wins_vs = self.existing_wins_vs
        self.losses_vs = self.existing_losses_vs
        self.h2h_pct = 0

        # meta variables
        self.sims_finished_at = {}
        self.sims_won_division = 0
        self.sims_finished_at_by_scenario = {}
        self.sims_won_division_by_scenario = {}

    def record_past_result(self, opponent, did_win):
        if did_win:
            self.wins_vs[opponent.espn_team.team_id] = self.wins_vs.get(opponent.espn_team.team_id, 0) + 1
        else:
            self.losses_vs[opponent.espn_team.team_id] = self.losses_vs.get(opponent.espn_team.team_id, 0) + 1

    def record_result(self, opponent, did_win):
        if did_win:
            self.final_wins += 1
            self.wins_vs[opponent.espn_team.team_id] = self.wins_vs.get(opponent.espn_team.team_id, 0) + 1
        else:
            self.final_losses += 1
            self.losses_vs[opponent.espn_team.team_id] = self.losses_vs.get(opponent.espn_team.team_id, 0) + 1

    def reset_sim(self):
        self.final_wins = self.espn_team.wins
        self.final_losses = self.espn_team.losses
        self.wins_vs = self.existing_wins_vs.copy()
        self.losses_vs = self.existing_losses_vs.copy()
        self.h2h_pct = 0

    @property
    def name(self):
        return self.espn_team.team_name

    def record_scenario_result(self, scenario, place, won_division=False):
        """Record one exhaustive result under a team's remaining-game scenario."""
        finishing = self.sims_finished_at_by_scenario.setdefault(scenario, {})
        finishing[place] = finishing.get(place, 0) + 1

        if won_division:
            wins = self.sims_won_division_by_scenario.setdefault(scenario, 0)
            self.sims_won_division_by_scenario[scenario] = wins + 1