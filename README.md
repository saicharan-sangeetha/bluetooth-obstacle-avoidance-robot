# Bluetooth robot with ultrasonic obstacle avoidance

**Robotics · 2024**

I built a mobile robot with two ways to steer. In autonomous mode it uses ultrasonic ranging to avoid obstacles. In manual mode a phone sends commands over Bluetooth. The control problem is deciding which input owns the next movement.

```mermaid
flowchart LR
    U[Ultrasonic sensor] --> A[Clear or blocked]
    P[Phone] --> B[Bluetooth command]
    A --> M{Mode selection}
    B --> M
    M --> D[Drive action]
```

## Run the controller model

This [Python model](src/controller.py) makes the mode decision testable on a laptop. It operates on discrete observations and sends no signals to a motor. It is a separate demonstration of the project idea. The original board firmware and pin assignments are outside this repository.

```sh
python run.py
python -m unittest discover -s tests -v
```

Python 3.10 or later is sufficient. Change the [scenario table](examples/scenarios.csv) to try other combinations, then run the [unit tests](tests/test_controller.py).

## Model results

| Mode | Observation | Action |
| --- | --- | --- |
| Auto | Path clear | Forward |
| Auto | Obstacle detected | Turn |
| Auto | Unknown reading | Stop |
| Manual | Left or right command | Follow the phone command |
| Manual | Missing or invalid command | Stop |

The example checks seven synthetic input combinations. Stopping on a missing command is a rule of this model. Physical stopping distance, link latency and sensor thresholds are unmeasured here.

## What I learned

Mode selection belongs in one place. Testing both inputs at the same time makes it clear which one determines the drive action and what happens when control returns to the ultrasonic sensor.
