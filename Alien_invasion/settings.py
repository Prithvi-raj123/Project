class Settings:
    """To store all the settings for Alien Invasion."""

    def __init__(self):

        self.screen_width = 1200
        self.screen_height = 800
        self.bg_color = (230,230,230)
        self.bullets_allowed = 3

        # Ship settings
        self.ship_speed = 2

        #Bullet settings
        self.bullet_speed = 1.0
        self.bullet_width = 3
        self.bullet_height = 15
        self.bullet_color = (60,60,60)

