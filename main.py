# Working with Sets
from pyscript import display 


G1 = {'John Lennon','Paul McCartney','George Harrison'}
G2 = {'John Lennon','Paul McCartney','Ringo Starr'}

display(f'Students involved in at least 1 club {G1 | G2}', target='output') # involved in at least 1 club (Union) 
display(f'Students who belong to both groups {G1 & G2}', target='output') # joined both (Intersection)
display(f'Students only in the 1st group {G1 - G2}', target='output') # joined the 1st (Difference)
display(f'Students only in the 2nd group {G2 - G1}', target='output') # joined the 2nd(Difference)
display(f'Students who are in exactly 1 club{G1 ^ G2}', target='output') # in exactly one club (Symmetric Difference)

