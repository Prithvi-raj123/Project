import pygame
import math

pygame.init()

WIDTH, HEIGHT = 1200, 800
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Planet Simulation")

YELLOW = (255, 255, 0)
BLUE = (100, 149, 237)
RED = (188, 39, 50)
DARK_GREY = (80, 78, 81)
WHITE = (225, 225, 225)
PURPLE = (38, 35, 66)
GREY = (100, 100, 100)


class Planet:
    AU = 149.6e6 * 1000
    G = 6.6742e-11
    TIMESTEP = 3600 * 24

    def __init__(self, x, y, radius, color, mass):
        self.x = x
        self.y = y
        self.radius = radius
        self.color = color
        self.mass = mass

        self.x_vel = 0
        self.y_vel = 0
        self.orbit = []
        self.sun = False
        self.distance_to_sun = 0

    def draw(self, win, SCALE):
        # Current position on screen
        x = self.x * SCALE + WIDTH / 2
        y = self.y * SCALE + HEIGHT / 2

        if len(self.orbit) > 1:
            updated_points = []

            for point in self.orbit:
                px, py = point
                px = px * SCALE + WIDTH / 2
                py = py * SCALE + HEIGHT / 2
                updated_points.append((px, py))

            # IMPORTANT: this is outside the for loop
            pygame.draw.lines(win, self.color, False, updated_points)

        pygame.draw.circle(win, self.color, (int(x), int(y)), self.radius)

    def force(self, other):
        other_x, other_y = other.x, other.y
        distance_x = other_x - self.x
        distance_y = other_y - self.y
        distance = math.sqrt(distance_x ** 2 + distance_y ** 2)

        if other.sun:
            self.distance_to_sun = distance

        force_of_attraction = self.G * self.mass * other.mass / distance ** 2
        theta = math.atan2(distance_y, distance_x)
        force_x = math.cos(theta) * force_of_attraction
        force_y = math.sin(theta) * force_of_attraction

        return force_x, force_y

    def update_position(self, planets):
        total_fx = total_fy = 0
        for planet in planets:
            if self == planet:
                continue

            fx, fy = self.force(planet)
            total_fx += fx
            total_fy += fy

        self.x_vel += total_fx / self.mass * self.TIMESTEP
        self.y_vel += total_fy / self.mass * self.TIMESTEP

        self.x += self.x_vel * self.TIMESTEP
        self.y += self.y_vel * self.TIMESTEP
        self.orbit.append((self.x, self.y))


def main():
    AU = 149.6e6 * 1000
    SCALE = 50 / AU
    run_time = True
    clock = pygame.time.Clock()

    sun = Planet(0, 0, 30, YELLOW, 1.98892 * 10**30)
    sun.sun = True

    earth = Planet(-1 * Planet.AU, 0, 16, BLUE, 5.9742 * 10**24)
    earth.y_vel = 29.783 * 1000

    mars = Planet(-1.52 * Planet.AU, 0, 12, RED, 6.39 * 10**23)
    mars.y_vel = 24.007 * 1000

    mercury = Planet(0.387 * Planet.AU, 0, 8, DARK_GREY, 3.30 * 10**23)
    mercury.y_vel = -47.4 * 1000

    venus = Planet(0.723 * Planet.AU, 0, 14, WHITE, 4.8685 * 10**24)
    venus.y_vel = -35.02 * 1000

    jupyter = Planet(5.2 * Planet.AU, 0, 25, PURPLE, 1.8 * 10 ** 27)
    jupyter.y_vel = -13.07 * 1000

    saturn = Planet(9.58 * Planet.AU, 0, 22, GREY, 5.68 * 10 ** 26)
    saturn.y_vel = -9.68 * 1000

    planets = [sun, earth, mars, mercury, venus, jupyter, saturn]

    while run_time:
        clock.tick(60)
        screen.fill((0, 0, 0))

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run_time = False

            if event.type == pygame.MOUSEWHEEL:
                if event.y > 0:
                    SCALE *= 1.1
                elif event.y < 0:
                    SCALE /= 1.1

        for planet in planets:
            if not planet.sun:
                planet.update_position(planets)

            planet.draw(screen, SCALE)

        pygame.display.update()

    pygame.quit()


if __name__ == "__main__":
    main()
    