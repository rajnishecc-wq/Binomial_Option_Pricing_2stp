#Binomial Option Pricing 2 step model
import numpy as np
import math as m
S0 = 105 # Stock Price
k = 100 # Strike Price
T = 0.5 # 6 months Time to Maturity
r = 0.05 # Risk Free Rate
SD = 0.2 # Standard Deviation of Stock Returns
N = 2 # Number of Steps
dt = T/N # Time Step

u = np.exp(SD*np.sqrt(dt)) # up factor using SD and time step
d = 1/u # down factor using up factor
print('Up factor:',u)
print('Down factor:',d)

#Risk Neutral Probability using continuous compounding:
p = (np.exp(r*dt)-d)/(u-d)
print("Risk Neutral Probability: ", p)

# Stock Price at time T=.05

Suu = S0*u*u
Sud = S0*u*d
Sdd = S0*d*d

# Call option payoff at time T=.05
Cuu = max(Suu-k,0)
Cud = max(Sud-k,0)
Cdd = max(Sdd-k,0)
print("Call Option Payoff if Stock goes up twice: ", Cuu)
print("Call Option Payoff if Stock goes up and down: ", Cud)
print("Call Option Payoff if Stock goes down twice: ", Cdd)

#Price at time T=.025
Cu = np.exp(-r*dt)*((p*Cuu)+((1-p)*Cud)) # Price of call option at time T=.025 if stock goes up at time T=.025
print("Call Option Price at time T=.025 if Stock goes up at time T=.025: ", Cu)
Cd = np.exp(-r*dt)*((p*Cud)+((1-p)*Cdd)) # Price of call option at time T=.025 if stock goes down at time T=.025
print("Call Option Price at time T=.025 if Stock goes down at time T=.025: ", Cd)

C = np.exp(-r*dt)*((p*Cu)+((1-p)*Cd)) # Price of call option at time T=0 if stock goes up at time T=.025)
print("Call option price at time T=0: ", C)