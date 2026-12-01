## Op Amp T Circuit Impedance Iterations
Here we are looping through a bunch of possible 5 impedance T circuits in the 
feedback loop of an op amp and finding the step response and frequency response
for each possible circuit. Each impedance can be R, L, or C, and we try every possible
non-duplicate combination. All components are set to a value of 1 ohm, henry, or farad. 
Some different impedance combinations produce the same transfer function.

![t circuit](./t-circuit.png)

This simulation is using a standard virtual ground op amp model. This means we are actually
modeling the op amp as having infinite gain. The consequence of this is the transient step responses, with complex impedances included not just pure resistance, 
look quite different from what we would expect using an op amp model in LTspice. They generally don't
match what you would really expect of a real life circuit. We can use a voltage controlled voltage source to model the equivalent 
of this in LTspice to verify the python code though. 

Really the op amp needs a finite gain response that falls off with frequency. I started implementing a single
pole op amp response which is closer to LTspice op amp model. However, I quickly started running into problems 
where the math could not be solved symbolically as you run into factoring issues, and I didn't want 
try to redo it with a numerical solution.  

Here we see the most basic case where the gain is -8, purely resistive like the origin problem.

![0 step response](./0_step_response.png)

![0 frequency response](./0_frequency_response.png)

These are obviously correct. 

Here we see index #152 where the step response and frequency response.

![152 step response](./152_step_response.png)

![152 frequency response](./152_frequency_response.png)

And here we see the matching circuit in ltspice.

![152 schematic lt](./152_schematic_lt.png)

![152 step response lt](./152_step_response_lt.png)

![152 frequency response lt](./152_frequency_response_lt.png)

The nearby 154 also matches quite well.

![154 step response](./154_step_response.png)

![154 frequency response](./154_frequency_response.png)

![154 schematic lt](./154_schematic_lt.png)

![154 step response lt](./154_step_response_lt.png)

![154 frequency response lt](./154_frequency_response_lt.png)

Obviously, these things are closer to a math equation than a real circuit at this point. No rails.
Infinite gain op amp that I already mentioned. Also, interestingly, only some of them matched LTspice 
even through I'm pretty sure the symbolic model is correct. Some of them produced ringing that was not
present in the symbolic Python model. This ringing seems to be a result of LTspice's numerical solutions.
As changing parameters like the time step had a drastic effect on the ringing waveform.  
