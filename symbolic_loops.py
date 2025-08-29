#!/usr/bin/env python
# coding: utf-8

# In[1]:


from sympy import symbols, Eq, solve

# Define symbols from multiple fields
U, DM, MA = symbols('U DM MA')
k_dm, k_ma, k_cosmo = symbols('k_dm k_ma k_cosmo')
cosmo_expansion_rate = symbols('cosmo_expansion_rate')

# Dataset of equations connecting different fields via the Unifying Particle (U)
grand_dataset = [
    Eq(DM, k_dm * U),
    Eq(MA, k_ma * U**2),
    Eq(cosmo_expansion_rate, k_cosmo / U)
]

print("Grand Dataset of Multi-Field Connections:")
for equation in grand_dataset:
    print(equation)


# In[2]:


# Isolate the Unifying Particle (U) from each equation
u_from_dark_matter = solve(grand_dataset[0], U)[0]
u_from_asymmetry = solve(grand_dataset[1], U)[0]
u_from_cosmo = solve(grand_dataset[2], U)[0]

# Now, we will create a symbolic equation that sets these three expressions equal to each other
grand_equation = Eq(u_from_dark_matter, u_from_asymmetry)
grand_equation = Eq(grand_equation.lhs, u_from_cosmo)

print("\nFinal Result of the Grand Unification Loop:")
print(grand_equation)



# In[ ]:




