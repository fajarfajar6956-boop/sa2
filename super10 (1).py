import base64, struct, zlib, shutil, subprocess

BLOB = "eNrtfV1oHFmW5m08hVSJOmcu4Z/Sb4GgHwxTg4OrJlSWBWuczTDyFExvTzwEqAr8YliYVUlED6F1jVk3fshEOw1l1yZsQMqTxgKL8OyDSEM1lfWgbI92JqmQurJVhdvgMKmBFhjk8Ppha1jYLe137o2QIvVXM9uyJbnj4qPMjIhMx7lx7/3Od8695zJ2gMUyzb1Ov8mOTJnfeFdyXTZPen0AaZquaZp+CZ/nS/js+q5l/jEOkeCoWTehpFmE4I2JN6iSN/Ed+lpxtEhntheXvtPB2MLh0D1s/bjkQ28Xb24xemNaxfCWWZy3zCIUrlvm1/2u9fVp13WnwzB8UjMtk49aC7xmdvJfWT2dff6vbv6du9jfH35/2g06oCZLyhEsTcg7jH35a7ws4qXEwmdhsy/b7LsUNlEHoeVmWbE/y1xI6WaWjdZDZq2tsoXwcvaI6BfLtsL5ytLJSysf9K2E1thKbaEZ8kuseXKVfbuebfIX2d+urWbX1say4VrIwrFVRio3wyxOr7OxD/kfsiNePuSXsuvrJOtsff05W/8wy/pWUFnRk21efgFFcbKJV9YHafLtfYqxP4wkG0la0nKkSwRye2F/8ahh/w42gD9K2E/vR03mAv/N1w3/m+ZeNoAZ4T8UK6Ia6iXgP2wAif+uu/Zd+M+OAP439zSOwu/Cfz9ruWGY4n+K/yn+p+X3pcyXrAgXdzEPmMLFo1VKuO150smiD8o2IN4/bymrwCVc3yioAjPGfXrj480fAyf/2I2Mg9Gd60faRjACiuZhQ8SmH/P+jSPhkiXrAMr50A2qvYNamL7l+o+J/BZrRbPzhml1wgjo4aPmzRelhf6V2v85/b/dpen+8FkRRs4C1KQfrkVyxPwAe+L/k+lHoRWm/D/F/xT/0/J7g/4E76M7cueY30a4eFQUSgjbVaei6xLkA9bNJvk+iB1DUWA9cWPT9ekkzsIIMMkISMRH3kz4REik3+DwBEgIkv1NmyeJDi508F0fxg4pTzVwy3UfwS54TNaBuQCdO0etIh8tFnmtWOc1s7/zV9bpm33+dP/fPcIXmGktQDqY6StboAfyq6MzDu6N/+7TJ8+eBGHxaYr/Kf6n+J+W35OS+v9T/3/q/9/B//8E+D/9zFp78nQhbI7t8ptslWdZCBg9+vjPwrU1QP4u+L+6ssJW+7IMpzYwM8X/tKTlNSjp/L90/t/vNP+vGR51/q/m/z1hxf5bgdsfuuD/4WgdXWMNz1dq13eShX194Vhf36Ox1ZNhuHpZWQCqZHeQI4b/DPjPUv6f4n9aUvxP8X9n/Kfxom8FYwdfYe5/WGUmxsuFsUMxErws/H8G/M/+1WqWQVX2V+B/a1D3EX70+0erlf8r8T/p/0/i/5HQL8X/FP/TkpZ/fUn9/4T/1q74D+z3gZ2Hn///bv7/06if03VzIVwyXeD/Woz/74D/B9L/H7KO5kq2o69vBcLZWMibK5fDJg+zT8LWkfAA+e/uxtF3+/8J/91ifxjuhP8uFHqW4n+K/yn+pyXl/68b/38N8P934/8u4f8vzYXTNy0XUgqf+Is3XXfpTxT+7+L/p9GzuaLkdeD/4feL/bdctz8MtvP/5veAC6tBONbn9oXhs76wD0YFMCLcwAnCg5WEvGKMSPE/xf+0pCXl/yn//zfz/+/Af3YE8P935P9L2RT/U/xP8T8taXntyg5jImyDUmQPqLwArWdZqz1wRHTcFQOA2aWFDlhAdd+P1z7eovWP5PsJl+iQXP9IuQ7qNyGwDlxa+EiTH2qt9qHrUp10MMoJUOxQckjKUqT7l4k6UPUxX5L+n1uuZT4NXfMpD5/0nVxZO7my4gIW+4t81CzyGuSFFfDnpdOdb9em+11yC4RP8AMnoGNnh8p78KuEDXRUMCAMzZt4+s/m8fQZ88kuXGXs+Qr7n+sccPfhre/T0RBtPmSl366F1tKt/xiGzd6Vy9mx8Hm2pT1RuIcDO/t4VsrqUZgf0QfQb05w4PspfPgXaPECdfCCzlD7+Pbyczb2zXo2vLz+/Dn9gQUEIyBch67fZFsNgQOc4/mqnIdpScvrX+ZLLkEixvIPduX3Ryv/wa7lFsa4D94kT0jd/yDG/ij3AWsq/MfxIqU+WIANsAAbYKHfkq4RsgG2+YS22ACHB/u/fIaXp2pcb56EXKLhjaweyvoUAv/5kmueBA9eWVl7svLEfRr6Vj/ZOHvZAKTjkbYBRov9HXiu86FZV+sWwhXWlNj/NmR9CcqYv11jtyDWUpb9FiAfXn7CVsLp8NvLTy7t9rOxz+PwW8dJ7N/E/fj02DfPT65+sz72HG/Ww7HL69lm+OI5LnqufAQwc9ilyA5IuX9a0nJ0UH7Hox+b5semzIVnMt/a5sInjItjAqPfkeDn48O0IL5J3E7NeWAtOQBDn/luvWSZdVOFfGQJl0om+UFumsWPb1qm1U8RD2A+2QCdwMTOFcvsfDFatDo2Yx31qH7ofZwL8PA867AU2QKb1KYZnpy3ZKDna9gA77iohtBfC5tP+m++0x9M3wrcH3Ty0olpXuvsd4Ogv/9mOO0+C9fCJ49+Dezvzyp9N/Ae8Bme5NnVS33ZVT6WDfsOAQKO8ZXmyT7eXLnU16TF+mE2bOX//g+yrFmEWNl5/4ME9kGZcJV0vBmt63hKPp1bHeyDW0/ZB0tr7Le04CM82ojX/ObtW80Xb/+P5ovnvDmxHjZf/MtzmAPPmxMnx5ov1insIa2ib6Hmh5DLwP31SL5Zfw3Qvg9KxNLc6tFA86HDl4/+c05LWtLybxwbX58u32RqYOtTr4r7y+FvhSL12fBSX8j7Ll1evXT5cnZsVcW6WXiLvvhxs+NjM1wwzeZN8OR/r+zDPsss9pHrwPU7KDxC60Fl9KS4Fpqnfeb2lzrMH4xK06Ajso3cjmRmgJdSQsVh+6JY9dj61gsAWwwcNru+0ldbf8FvsS9PLzL2zjTU/DVjX97E6XdgKH4J0/bZWvHLm31W0fwWeq5ZLi9N87fDX//fvqd/8utg+vHp/q/rYVC0rDq/YZK4/MdFi1t1a9otWY/Wmu7i000wieeHkG1I9qK5QHWxHw2s+Q3BFNtlfsPbL/iSsz62+u2/PM82d/j/sqOuxeYp9iFzg+N+5+NblfwAmrtFt+PWWqmjmYXtw5odLf+T+xRSV3ILD7gZph7ztKQlLSn+vwb4Py8duksfW+GCtQv+1zsU9ssdI+q74T/FCdZePjT8/+D/tJz3+LvhvwuxNvF/zX20xsLFpy8b+18W/s9vuAeheQn43wT+sx3xn7AfuC+xv1RnrJkS5bSkJS2vfSl9vMd+CjJOcvSmR8y3vp1nf4G/fwFl/uINCpX7/qhZ9z825XpJk40S4y/S8pE34sUhfiSxRbBTvbwRySuonmarafBtlvU9f05+7b7/vH554tQlWD/zuKX5osrVOMZZk59kffxkFrJGhlC0NgaGjkXzQFah0xjejN0yrdXwlhWFi+K4ET4Xb5hmJ4/kBVWA73fIOSH9v2TsB4BPihmNRrIPpW/T5vn2+VZH9To/eWv9+dgHO6M/2SHhWDHMruHZWk1aC9QMW/bICPuflW5N/3rJ/NqFXfdLVuzvYH7ivk23c8Xtv/li+p/fCZrT/TfZl0FL+qvRaF7I91k6ly4taUnLa1Qkb9q9uEdUqwj7FS6+MW8BqOcZaQpS7JtFmjJYlGtEaFOo4ptyb0hAxxtkF8T7Qu6G/1ttgFfrzRl7DhtgHTbAurQBrq5fVvthbmI/4X5IAuwPm+HYm8D+4pvz5gemawH7ixL7IauhaYU3N/C/uBv+F0GnXWC/eRPY/0vF//cZ/5t72QCwcWqwAT6ADbAEGyC71QbAlWsLYbZkAf+lTbcF/5+cflZyU/xPS1rSkpZtGPb6FoWJxWiDaDXn802i+HXCeIL+pVHTjP0csR+gA7ZBcZP/F/eqP99/qRNEI1xMwH/fClDyebbvf62vvjjxNjf5yZWY70shvg/Ml1fP01z2N+dXfeA9FB1b8q1V4P6fkDw1zS//uWg+Or2B/9t5P3CxCFwk3k+4/4N6B7NKHWzU38R+d1/U38B9EnJyrCcjV+uX+4D94dLzb8ZW13fA/6esNG8+DUeXaN0LzXllrfhvTT8rmV8HS+bpm2Gx/5fs9M1W/D8N3D/d339zur+/vzntPgL+t/x+PcL+p2lUIC1pSUtaDlv5OCE72ADAakqOSM6ON/GnWJfufblGJOL30jYw35DpMnHsDdei7FB74D/wo74AbPnly8Z+uZ5tV+wnbEz6/GMbIAsbIMs6moSNZOOsQmPgvzsGuI9tgFuE/ze/G/9/sKCw3ywR/rOXgP9J7A+/xYFvk1RbYv/l9dX1D/E3zG6bnWeuQUfTHw3J9x8S/jdb8f+dFP/Tkpa0pKWlzEuZ3+sS96hrJzWk6WA+ic/mF/x5f8EHyJc65s16fd4s0hrQeXIDjKo80j4MAJdyCtQt03dHzZ18JnHs/yXF/5sK/5rh5moDevsNwO/b52Hfc8j6WPhifQW2wIrUsRnOs75LS82TK5CTS9mw8WiNMh+ujXGlS8ksub65QNMffNJS5Ylasopx6D+2A2JjYNMe8BX2m76aA2kWfdhKC3jtkHGA372Qjs0+lbenL7IDNsuLE5dumJc+/GD9eTN8vuO3+cki7B4L0kz4P+Lzq4FrjfU/K40Fbrhq1hklfFhK+v8pxgFbZxq2zhO3/xELWv3/ZOPENkCQjhppSUtaXpfS8VprBsRiJebPg9R34NWfB3n1SfzRBXd+tOh3jJpFlQtKpowsyrl/oypA4Nbx3rV2n/9HORPqLxn748Vozax8C+zPAvvDGPsJG2W8u+9SKcZ+Ft5YYs0nj7Lsy0fhWhgqXWihA9kAdWuB8D/KFSkNgeJ34D90lEK5A1B9RcJ+mg9QZ/uD/81wV+yX+LwH9lMphmPcgg3Q7FPCttgAS3iIq0FYGnvnZjgWLLJV4H/YsZnnJ8X/tKQlLa9jSdf/pev/0/X/6fr/tKQlLSn+/x7if7r+P13/n67/T8vrVMYhpyCcsTNcHclPXjO4fopvL3Q6P9nGNG634+PETueTpQ0yoX6c8WOHQd1TuBXNZePo4zRB6wzuGYpCIT7Oee2GZXYmfZfkzeS+Zdb8kkVOTtKxk/vcrC9w03rATfNBj1m0FszijSIlhudQluu0j1pbJMcgExCd9dCBV/tcSQYhb0XP+NQ/+r5v+P6o9qBk3iDdPoGIT0yuC8EnhN3iuFU1YFHMF5eYQs5j44v4Ro9pdp43zdyA+SNxwRwIls2BC8Puo0BAR7uH63Yv1/WA67yXC67hp4XQuCFO8WS7ILkO+VnURib26QEnZDCSM5GMc93B0y6ZXOMlCO5rQ3Rha/oNpTT4+0Ljk2JPA8ffgwwLsXwBEjwOerTgwgNt+D2hLVsD55bNH52bNs1zqJRzweiCmHDwo7Lj6JGoX9dIdENMJHS9HsmxSNr277nv1A6kCEMIEgdi0HsqNt7YOGLTud6GeMgD0csby7wRCfTvhTSCQEx/LUiW338Xck48HB0WgSXEYlGIxtca/VgsDsSOf59+nv7jth3Gh6S87EJ3MQ5hZ4Uoe5CzhigP2k55EscKOKEtB0ILFoUIfDzvGuqoNz8olu9eEWJ2yhA8GEYbh6BlvAX5ee2q/TP/55O9/uMry7XHU5HybULcYUJ4GWHfyTjG9YwQeUjh4Ic/b1KUoUd5yhHMcxxWvuLg4CDzpiYhhXyh4NioB2eSxLDzU45he1ccO+MVZjNlz+n1r6Ja0B+Cqzjr2M7spHPXMwpe2fAy5SmR95iwZzPCmc04jsecuxl23QNmzHqsADnwUi7TTZSpJiIpt1QPy0wxNlXIsGuFTJllGP2Lvkl/ZssMFcFYoR2/xHBF9O34Ki+Tke/jH88cfvyncVGjoVFhoxwyHOZwbuyC/04b4ZsD4fZ34T+NazphP31n4jCoi3sc5zk2nsuxHISw/5TGGUZpyO3zudzx3JbCvVzutjeS8+g9ynHu8dzMDM/l7miQLhyeyeXO09kRqoFt2K8T/gvWBTlAG4/kTNnzvHHPGzlzeyT3p7hjgdvW+fmcDtgiye1UoLiG6zRVG/cgqKPjOr4tcgMQUa3g7VDuflXvgp3TBeW7oXwV7QOvqFke/bqu7XRz8di/T+bhH0X2zlsJO8CIZBB3o3MxkoMxMsIdYfMJh1BaB0CTiAtKYzzPmbkLua453PyQJmWOLql8Vu0SVXFHDA0JAaXPVnIDZy/mcmdRKWerIzNQEraOTvaOjf8CnQjmBr6vadLA0sX3InsnafPYkVzfH/0HE897W5GmWFQICwfxZxIyHtsDvHtOzPGKIIW5DpmTdYDPQ6JSrfKL9wXJ3MUBUbl41qiMfGRUc464hwYwd18kf14oLLSvQ/KQNrIHrr9CrN9Z/9g8MYRx3THG88oWkELoLSqfC/FFVYgqpDKHS7vpoKosqFcdEt2oCtSSOA7587kh4zwdw+WVuepmzUqbZxBfn4xsAZLZQ4B/g4KVbYddg77eYGQDQNjULEHcdeD+XdgGd68YogA7II86ofeeZ9hlbzIPRYfEp3MfCbv6kZBXzE4KG1fYHs7C3rmeYY6Rga7tTAD4pQ3gZOSvHwowJPwvZ7zoZjJbbQAvM1XABVN0LMPKXkad3yiF2bI3m2Ge/CJdsNV+AP57+CYdLR8dG4DKJNED9fbaJNoHZzAAxjVlB0SDuOL/7cA4PF8M78Rr2yI7gC7Rd/vxPPW9tsOgJrD+DL/BTt0w2SfKd3uN8xvg/voZBVLg9MVtPgCt5sr53LwGuBjt4e5oZ8T/F1r5v+T+m5wfP0d+knb8blsPP1APiMSEM5rvSx8Ar1mnuCXnbGn4AzpcJ4AubZ28VXTdeg/4cg2608nd+X9v8VHAwf2PkQ+gFxKgEno3ibA0AHa7uX3EBNLzWkLGIxtX2gSRIYKBvGQC30q6pgsdtBXUXOi649TU/j/kv38c+QCGhda4oInhr0ANF+tBDwf/5+D/OvH/IOL/dcX/pY5CSUz66dchtuY4mkY6ticktntim2Cf/B9G0uaJfR8kMH4MPbJ1cF9ia9Ea/KrW2+gF5+/txT8lDf6QN5btYDg4Nf21ziGN909AOvXg/R4RjPaKwBq2e98HJRTS1tHI1hHatp8XSXvHTvg/9vH5X9sT/5P+D0eIM0DoM5FPgEQ4DwPcOGR5Edf14siytBdgxYg8DjQC4fMGZFj8Lb8qGm89Fr3/9BiU2B8WvZAW/4eDN8YxfDimfAKirf2ghz8oxa6A+5cNJYzsgUmblYnVegWbeP8VqAvctwuDgPCCk/cMcHtDzGbweJdrj4XohfwmENcLhlPwBm3bgw1QJgthCqoz4dxlws4owQM28hnJqAveYRj/PXLCTCl0zsTwXY5tgPbMFVgrHm71Gt1udF15A8Kdu2U6UQb/92aluyB5lkkdZyPLwiur18zR8QOcikyBPJiSDkyUrkxtC7/HWaDodcK2tigGoO/G/5N+gENB/9k4OOipC2z8fI6B7P07kD3g/nnoSfEOqUduJx/AbdDgEXrFBSNdPDdynPg/ZKaF/+sYxED3mS75vx7X0THU4UQXf2UekPEtcibixX+kcc+743meBoV03P2IvGvya4zMkO4jO9D/ma4Rqb86uSv/7wb/59BRJxmCVDWuDQELiBNrifax1edLbeN7kewT/4/lTNL3L/3/uC9dygj5PEaIsOsJHISauagOPot8AGD6IHpiqAIWeG+m2sXB/3Xwf534fzXi/zOK/wtN9ReNRCgc1IS2iYTfS+h6bIvv/yXYP7vzX8InjfTmMH00orYSB0WFD9nd+pDye2gfabxb+j4En6uIavcXAtwfYlTA/z+FVC92icpIt/g81y26Lw5t8F/p7tc2zIwYQY8l7Z8D6f24iWvk/8f9Afo2hT47dOcV3za0z1ERROa7cecVdfe4qDBpdM9V7SqfM6p8SFyE1I5XRfd9yf1Rb9WhCOfbUb+o6+sJoc/OwdNfKFOmG8EjYmdtA/xflD0PMoX35YLtKc6fLxh2vuA4dgHQPlsw8l6+MOU5k8rJ0V017F9UHQcn6cLClFGYBP13vFlUYAbVCLGZbdyBLeAx4XkZe9bLFDKHwQCYAv6XyQYoJOIAMYcvz7JJp5C55syyzBTZAaD4U5kEx3fybMpph7FUZtJRMJth5eR5GRvIqB/PbOH/R8QPkJZdiuPs7FONXCYY8rRd7R+nQPMC9r3/lzdfYW2iI0cf0dMA8uWpWc9z8oUr1I0NMWmTvc/GyzDmC7OemBRnFRYYCRFOBBCO4xhRaDiGDFniiLbghpBc+m8Aef+J89pfC37jBKDV4bzzARc/9I1PFnzxE4hV9IVp+gYt9I5wTm97E/Xx17CPijbnNK3C7OyB7GY7bsaPvPKm3rLnQedr7eS/LMNmH7Qd+0oelMUrFNBTC+UrxnUMcdenMCBNGYY9CfU8DOVgLNCfdFimWGYAXhOAvz2WKgbDosEbTi/nw5AG6DAPQISHl3Gd+MkJAYUEFMKrKfioGfCaORxw670LwSjNkYCY79LU/9HIeVRUQn6VnhvmCf+GWayPmkXaO3nB2jhNLydU3Ohnsf+oLbIf25XobaSj8tVCZ6l7Mj6JJw4dSVfovAzde9nUw5rn/ca/kn8YUN0sN/6pp7eAp9XDG74fNPwAyk+qOqG6aVwVYhFqmvUgmMbdi+WSCSshiJ9+MLy8uPhoOBg1Hy2b5o++Ms2BB6M/Ej0P/HME+NyK/Ed/9pemOXzBLA4P/1f+3vBxviyOPxbvXajhFPnWOH6au9YC5+/+pOfGgt8zirfFHjlvIqEv6U6fJ6I6QSOQbTzZBlr9r9TGqa1Tm6e2L/sAo+8oltbS1sk7jz5AfYH6RGQebDL4yE9AfSHqE9T0ecR5aKbHhCEdHWJjHomxHPiCZr2Qk4l8p4IrT5D0j+pOT2u41KYxgThDbPvJ+UNt+xYL298xjhxKNMZhrNs1ugp9nEKKFWl57Qr41Lixa/DEybdTL9/rB+z9j3/E41pZQX4iVkWHvSmv7AwS9hnXIGUI9WAa5bwrQgxep8ivkwR/0VYw1LjnbLqERdKTy9W4Jrgj5Og3IbogxzV+57jQ/nQAwzV4zsBdwY97/PyMklwulpkNHur8ARP8p21coykVUo53QXaKC8j5o8fUvEoVu2u12RnN2SmTeIWyM2l4U7NTngfJT05OGrYRh7YnE1HpjfeiAs5W/Ry85gsZxN3QU+fdnHdD5rrnNF7t5tpQhc5fgI7kL4llJFfht3OiynNDojoiyENCDqSRTUdCsnSdzx33zqMiRiJpPX28dc4oCY99SFJIR6mrnKfUgoEyrjm5+TQ/he7dXv4Xc573i6o39Ysq1U2ldr+7O0dK8blqtQoRSunIwJsD279XhTIz1epFmh/y6UgOTaQqGwVKdahy7979oepI7n4llxuAiDsjA6LrtndWno8VGbiQQ31Ahi7wITV74r4Yku6V41EVUXPgfOBCF5pI18iMxnNdEhPbEpKoh2MK/z0WxW9lhDWmWJvNPmrrU7K9D16nPpB00G7OfDAknlMfoL5AfULNDtze7iX6G6pvCI0QEP8m0BMm6BXH0BdUn0CZq3qcWk6iyHgQvk59oyt5Qn7Hbku6BWT88Jhq8wcTLpVj3K4xFNKTxrpXOMalJS2vEON3O+PQMKDtdppMXg6Wvadt/VJumeagliUGljOZpOV9FsOkMVVwnClDGDS1eZZ8nMzBqKf4fTymbyl8c/zT1Lx45SieiNm/kEsF1HhnaDVwnE8goxgZLSEeOG38hn6Oj/Jz3OI9NbMTdHeBKK//wKSsbxgj/hvq6sc2pPMY//EJnf+4yPmPTQ7evCP/j9cJ2MrkmYqG/PKGDeRduwL1UfeFSehoeIW8Q/jPPCifH1SeZ/LtbjoxMPobdmTq4OhyI/YB2OD+D3kDDI7i34r7LxP3bwQBzWcA7+/hn5h18RNw2xumGYDRDveOmu8t18zHA4EFAlzn4PY9lPfnRpQUJ+EDOGeZP+yxzBM94Pp1SFFJZ8yLaY6MbhMOkB1wPYoh6Rt8mHSUupLOm9hXjmYcTxkRTSWdofsy6qAX/L/mFR76syCn5OPY7gMwgpjgQ8kJqMqnHwcB3XmwaJkG5wHxWPrp6WB5Gvx/cSv/r/k90idk7sL/G+D/XPL/IldS73Etc4Fbn4D/9/CI/+ub/g7SWVd1gLqgOqG6UW2cbD3Z5stb2wq1cWrr1Oap7VMfoL7Qiv/JGYqG8nVR4JptGL0Tqs3Lts8T9i+PLAdpBRgR5k9E/jBJ9BuBz6n1tBZdmQBO27ltx/kxmkdlRz03nhPRdhBjHJM1oNFYtyu/xxhXeOVjXFrScijMg73xfQ//v+o7zsvo1jQGYjy8Vsh4U4WI+nseSI1H65vAbaauGPakcIxBDHYb7orCpNgJ/a+1HKTQMA2DGPm1yCsqR7nINpDj3228nsexEU4zAfhtXfDzWhcf4aDzvOu2pLszRHk9mkJB4wO/ADkPPnf+p5Djbfx8bgJC5PH4bkrKmIGC/4IM0204vr1rUHgShxyGAf8K9CxAOa9Q8HDprFNwRJ78wYYh8hIYVcQDVgGuU1hhgPwboupLH4Di/gYY3FDM/eci7v+5rLFcl7iQm6GFAkOQCpQS3SO5Ibz5TFQVqQWv7yJuf367D6ALOsYyo7hwUggK2GYMYGP+aMSH9XbSUepKOpPum4GQWbl+CzpKXaEzdK/gULdX+MVcwflF9Yr4tEo+jk939gFIj/gXFUPQgYufVat0v9V7uRyedDV2EF2sVi6C/9/byv/veF2yXezF/7ni/zH3l/NmeI74f5ecfaL4v57Ql0c2gPL9U93INl6+Fs3hYtvwn9o4tXVq89T2qQ9QX6A+sRP+S/RHX2By/jOdj9q6bPO66gPb+kbc9iNfWGwj0N1XwP9p9ks840WLZ0bTG12cVbAvohhC24Zvw1bYqbODWxtxiMe4tKTlJReMq84e8ft8O6MV4nv9QhtzDsr8PdO6fpNieOMa9Km1ruG0zJLrcvDwop7IT1/zLZNTotqia8bR/RMY0MBGbfME1ynrgdrH5YQfhwtUfMCOPKObAQTq/HbZywiM0+IOIDcOtEKCwBYboQmw9qnZjDcJpm44dwvCzkOMfItnI/FKHl+PVt2Mc87eUjkbxlXOBn4tEvrMwbkpCF3zfQuffF7q5HLtAki5fGOaCypd/cK7qA1RMoufqAUPRV6ktRzmwoJlWg9wiOQ9UPdhnB+2QGW5tUAqLi8HQe+A6O3FS6+wH0KcIK4Czq/mOf+5p2Q43+DDNg/klAKFN45xfdKZvEvmScGZZYP23cygcDyg9axh27OZrRF9fFKzG+Sa4wzpuKFvpLNcw/qWXNdKJeD8PcpaEDRQ442Brxo86N1wZwSlhd6vgjpUWBzubTRw7fAiZJk3hgWnbAeNxyLILfpiOXCD93z/z746JxZpJbzlC75o1klH/5whzOLjwLcWuPhHq8cRi2gxvZzyIySd59DZrvEA9eE/7sUD6YGQjqQr6Uy6Ux1QXVxFnTRQN6RjNLshmlzd2gZUG6e2Lud0bscfRb4bVBHU9lWfpjm/Kq7N8bSCyCUfLdOwycIVUUCfB4vmqaAROEFv41Qj6NVo5gdUifuFmiwiDDxTo+ZfhTx2Ah91Rg8YvSGAjsu4AyHniqBNUB9AX6A+QX2jgTY+jLZObZ7aPvUB6gtxiILaeLIN7PucMVkfhT3i92jNu7v3D3KMS0taXkXsaxer2MnTeLHb+faDi31F+Zsod1PSfnHEuMHvJJZmyJUNNNW/DOKljaj1DJ7MbUA5DhRRjcOVAw4XOfsUzw1AciQ033/AE3ZhXCRmCOhbV5GRn1bQHIC7np0fvL4xnTDyvW96LUDIZj02eN3J2MADSDukZbjzIltBBnklgfMU/sc5m06p4Ph4Qvh5RTBvQzFwL4+PHOdy7QJIuXyjQu7EzgfwIvDmQrzEA8fAwWfo/J1IhiDdsXDQVZowUKlWu4Xo1vAC4lfpRnVVo+X9IpFRKE/L5nUIr1DcPKqevJOZnZql2QlePj/p2YadtzdrKO9FRDU5/s+WSWj9VIYldZWTA+J6OLOB/1X6f/GvOgdaP4fHw+k+dQif06ojM92V6gxUuDek6XO4VrsHmcN5nMazn/uMV8U9T1Sq4P7UOrr4PVgylZzHxT1UAHSkUH8u91nVo/j9bVwg7gFFu3k0Z36jfHFOiDkOu4FXv+ieQ23NyakGeaESA9mkO9UB1cXfo05qqBvSkXQlnZN14EVtQLVxmafsFNshxwFXwfe52L2OPiD9+hvnu2UF8a1heJkTaJw8HfdyehX1gjvWK363sKs9wqGvSM4uhlRiAIFKEnN4qKSSX6061epHBvWNL3CgQkkvaK4IWcfUB9AXZJ9A36ihjX+k2vostX3qA8n5CXIST1nlkClvXXz+ksc4VX+6oLFut/M0xrWnQJGW17PsZdsWYLXv7h9w2pn+HQt8XmK/ifP8RX278I+Uu+GMGttqmyNdzR/HmOS6Lie2T2yYaL/yAYxS8lozdvDjz6ki/pidum0WhW2a70J+aMeTA9TKsXiJuxCn1OFlqgFa/iWtg8T8AmJDlEYuvuE7NJZgoHOcArDfnhXSFW9PbVWMIryZjMKDQplGRMpRYWg0VrNBlbfxmrbJh2kGesIH4Eu1oVrsA0iUugU6S/zfjfi/q/g/7dj3E/x5sNDK/68S/z+3HPT+Obi/+Ar8H3xa8W2V6O+UtJ2GY7Eb/GoBPNGOub8KPthTzmRBYp5T8Ji4TrPuB6OgvWHPRrMbMwkb6G67x/KogHxBLWCU/F9Tuss6oLqgOkHd4BnjfgLi/19J/p8DMccLjjVgBATE/3MR/w9wopc3wP8bDaUGuQi28v8e8H9dNKw6LjFd0tHnjcAs+twvmT1aLfoel9w/sU5ACHB/O8n9iRurWRiOSqYD3akO/jvqooE6aaBuSEfSlXT2khyY1lWrA3FOg/Fd+P9yAtdlH6C+gNYj+wZvoBJ6t+G/9ONT31gOfLPRiwoLONUb6iOQupFzQ7VgIZMCNPCGVov4/jDqZ1i1b+oAG9x/c36Bo3xmDvWNYehIbZ3avGz76AN3koMM2vhs1Oa3z2546WMci8a4XUP8upws0X4QY1xa0vJyibRj7B3b0vfG9/zBNn4aDzXVv43bEUe+HedwkCuQ+G1PqBx/cik/5TMk2r+V/8fYnsOf3HEOrofX3IAUDGjtG0ObptZ4C3AsYegykC7rASLyBadl2WA0d1AN5eUMKJGnorN3M4Z9d9Z2RB5D5bYUeJL/0oDUnqH8oRgRDb4RA0jg/niEiXJO/qYPwONRUoPYB5BMa4B/O/F/qpYL+HNnRvH/2AcwBP4vzlaq3WfB/UH7tSr+2AZeHFhBttBINvn/0HWdf1QA9y+AJpKPmYQiJndRNQWanzBFC89ogoKdnwQbLgAhJilHanLBcTvlToXZ4+Ag4IJd0xL68sgGiHz/VDd4xuCqVeL/lYj/a7xahX1CwoeI/4uI/w/xShU2Afi/Dr5cUdR57jPRyv/P0icxB931ai5HOno2TuY8ajJdxp0qtO3mtuL+1cgfZIP72+D+hST3J25MOkpdSWfoTnXw96iLGuqkhrohHUlX0rnd2wiDyDqJ8sdqu2F/hP+Uu1C2+XGe8I0w2bcdmohQpYyOenIKnpDxefpeperl5rpRb5+jMr74HPXxBQX1v9ApMwLxf5i0Q2jrc0MctatDhsTnkGgRRfsG90+afHjgMaH+CG2c2jq1eWr7sg/cpRCAcgJQG6e2/rLS5R3xMS4t+1vKLJkHWeVGjo/LFkg5kDNqzXFB5UZujU9SDmTKhUx5D2bLre6qrXmQKTfigReaP0S5rinnNeW+9hyHcmFTTmzKjU05rinXNeW8ptzXlAObMoIt9wyLh37DoRzXlOuacl5T7mvKgS0ECeXCKsjxm3JdU85ryn1N+S8pF7bMiZ0/BPkvwLIp17nMeU65zz2V+3Q8CuDPLvYM3130G/nf+G8ZD3t+A7bzM0hNLHMIaJA9KzOCDoO8ga/ZPcSDUD+PAx2cj0b/AqNc5zLnuX0nI3Ogy9ynMi+K/YrsoKS0nItSsxmxb8KI13jHor8PemeB2RUDsbxwVTz4elh8Ann/kSABY0ZVNATlxO/tjQSfA35V9DZUMgU7Tpyghn87michoWCvfPf7mP8nznkU73+wsScC7XGQjFRwLZ6qNkHL00+J0YXggWk+hjx68Jfm8IMLRTzVr5b1cwOBXgsWidcP0G4I+PZXFPWvWe/2jkZ7/5pmJ+1xoCV3VQC+1iFmHf8D7KQ43xNJvP9Bck+EfSixrm+xHXIh0x4XUnuKiwjegO6BpvGGoXGaK1MTwbS7PHDBHA4umAPiL80LOdM8fsM0axyVwi2T0juY5rvCLPqu2uq4pRRpjwsyuXAJvvEul+s66uf0Bd+3fd//m1jPn7HNef6vdFMQ6Mi01piRsh01OX9ogXTstMzRomXWzpkmP1c0+WjJ5D6/wVVuVL9Y93vI/xOtbNkoN8xiZ4+ap7qxZhPXM7PYxlz9sOR/l7GjveJHLYXsSNoLh/bE2ek8dRzaC4f2xJHnj6kfP7j1m/9m7FcRVlpTu4n/MX5HKY7pT3mKciNvic9SgmRpuFJOZMqNvBX7y9H/JOOamcwhUXtqVua8ptzXlAObcmFTTuzyoKAc15TrmnJeUx4synD9adUQn3Z/BLN+TlCOa8p1TTmvZe5ruoLeO7P4nB8kxWn+EuW8ltgPQ4ByYcuc2NcPgf5Tm/nOKfc55UDfSPIjF3h3D0naWKketyvd/wBud15QtvMKp2NcLaazKQ5KWfGM7iggWqWs6TLGPcs2851Ptskc6PZmfoED9I3IGIkR5bqnzAeU+97YtvTxYrcQuc+Ek6van84M2XfuD4kL97vFxfuchPheBQACMii6uyEAO5oAMMS7UUs8xvu2KOf99dbUSTvrn9wLaR9KHAcytmAhyR+pgI3KgUh7H8g9EGgJO01fp3xOIzPVO7ncZ5D7dy7khu6IHO10UBFnRVXcpkkDUBYKV7gU0X07N9A9srHMYUBsbKUAZHVOyT0QZvBf5GYoB6Tg8TpOO4H5ce7jfcr/eIbtsf9BvM9FxPrngPlVwOAcIPA2IPC2Vr2Yq6ABDFVFTogLclEK7X1xnqNS1O4YupoL4+24VUa8z0XuONdwHeVD+GlupuvYjOe1geVnjrGD3f+A9jiRe53QnifbbADOZ6Lsp/Q8b5+FsmfJWTiS4x4/H+VG9XIzXpdK59FaaO8U2uOE9jpRe55MyC1Wcrk2lpNrWg4D7G3MH9XYDnNIt4K7mkNKdz7u7IL/Nu2FE696iPM36ezgcjj9K0GwvCUH8lSUGzm+JE6uNkW5kAneKTdy8ixhnUwa3S4TJpcpN3KM/fHuCnEOZOnDPSz5n8lbQTmvZe7rKA825cQWKsc15bqmnNeU+5pyYAc/F2KxAQHZVTmuyx7lvKbc15QDG5g3CE5MfgBDJo1GbVHOa/Jmb+TBljmxxUErfy3Oc065Xin3OeVAT/LfZR/c1oeii3/bEIs/6xUP+T+B7PmiFxL0gvJPqtgtLqZYKA6IxzQpmpLEXZVTAtsiOaZynzst/Hevm2vfX6w/swULJR5uX/GoJjHoEhPxeB9+3TCWwf0bC4GofR1oN77u1X4Mef8Rh0wEy4EBwn+Vg/Q3GpFwPtzobegPee8OCfVVMIVy4lNu/GTO4yQW2vvHf2Osj3HwWkLGaY8DudeB3JVg0xUQpavTNcX/SxH/D4j/a+D/HPyf14LS42BYf29Z6ANQdTni/otqzX8dXK+H9jhQkSHKe6xrddQtuL8QETDGWB/j4Na9EPbx+e9YIviP3R6NU5TbAK/E/c9ovMaDaauxB/+HmnjXw816reS6rTtl0Em5h0ad1szUdbmPZJFPFHu45P6+rx87UOyX7JfXaK+Ta8n40UaMRGvl/6MR/7+x4PLaAuqrh/I2+Kbbo2/j/mpvVKpbynXe1sl5Ow6/aZrvMrNzgnXSGkf9UER5N9Z67tI+VF6TeG0NzR2hvXCidZGbASPCfcpNacu9cOK4CDn48oef9yf5P71GOZE3+b3a1qAscyBTLmSVE3kz76NccIwLZA7kssqJTLmRt87ZzagfVzmRZw8D/JcLlOuacl5T7muZAxskhXJiU25synFNua4p57Ut01s7TvW/GDYFUokaU45rynVNOa8p9zXlwJYXSl+AZ1COa8p1TTmvKfc15cCmXNiUE5tyYx+4/s7Ouc+vRXZBpTpnVKQP4OKcqJ7vAdG9D6na3bxqVLvnaJmezIUOZYYgc0LNbf9Ctw1/iEDeYTvnPqec6Ae2A9QG/p3ZsF5iYI6i8jFLr9yfE3O5L8TczJC4fb8K7v8RZMhWee/F53NVMdQtQ956ZY7rn+qKB1c01BuXDpBjMvsO7SbM1fwIlUN2d//HS8K/5N4HG3sibFo9tO8RVxLtiSAXpiv+PxLx/yrxfw38XwP/57erI5/hqQ9VZGZ8UYm4/72N+RS5roTdI/c+mCEuPKP2Q9BUAiOWjAEk937Y5/0fzuwUC9oI+uPmoHtFl9tU8ArkNgkH/5/bk/8TQ+7iuZnbO26VIaebUC4DeR3VCddwuQ7uf9bzuJ7c++FV732s2C+/fUrtdabmR2iS+9OeKDR/VGvh/zRvhvj/+Zkcv02qdXE1P6ZrJ+6fi+ZSTpAchx2AQ3+Qyw2w3PE2NkB7ohwOh/gptsva0SS/13hiDskgWS6T+S38X49zONBeOJMR6E+8ZN7//wCREOmD"
PAL = [0, 32767, 20479, 19455, 13247, 1023, 26425, 959, 831, 1759, 671, 506, 409, 275, 1358, 2171]

P = "src/game/shared/stage/player.c"
H = "include/game/shared/stage/player.h"

# selalu mulai dari kode asli, jadi mod lama (m - m8) tidak bentrok
B = "src/game/sa2/stage/boost_effect.c"
C = "src/game/sa2/stage/player_callbacks.c"
S1 = "src/game/sa2/stage/interactables/leaf_forest/spikes.c"
S2 = "src/game/sa2/stage/interactables/techno_base/spike_platform.c"
subprocess.check_call(["git", "checkout", "--", P, H, B, C, S1, S2])
s = open(P).read()

def sub(old, new):
    global s
    assert s.count(old) == 1, "tidak cocok: " + old
    s = s.replace(old, new)

MOD = r'''
#if (GAME == GAME_SA2) && !defined(COLLECT_RINGS_ROM)
#include "mod_sprites.h"

/* MOD Super Sonic */
static void Mod_SuperEnd(Player *p)
{
    s32 i;

    for (i = 0; i < p->modCount; i++) {
        gObjPalette[p->spriteInfoBody->s.palId * 16 + p->modIdx[i]] = p->modOrig[i];
    }
    gFlags |= FLAGS_UPDATE_SPRITE_PALETTES;

    p->modOn = 0;
    p->modCount = 0;
    /* kalau sedang pakai item kebal asli, biarkan habis sendiri */
    p->timerInvincibility = (p->itemEffect & PLAYER_ITEM_EFFECT__INVINCIBILITY) ? 1 : 0;
}

/* arah + B: langsung melesat. Biasa: ring habis 1 per detik. Super: gratis */
static void Mod_InstaBoost(Player *p)
{
    bool32 left;
    u16 dir;

    if (IS_MULTI_PLAYER || gSelectedCharacter != CHARACTER_SONIC || !IS_ALIVE(p)) {
        return;
    }

    if (p->modDash) {
        if (!p->isBoosting || (p->moveState & MOVESTATE_GOAL_REACHED)) {
            p->modDash = 0;
        } else {
            if (!p->modOn) {
                if (++p->modDashTimer >= 60) {
                    p->modDashTimer = 0;
                    if (gRingCount > 0) {
                        gRingCount--;
                    }
                }
                if (gRingCount == 0) {
                    p->modDash = 0;
                    p->isBoosting = FALSE;
                    p->boostSpeed = 0;
                    p->qSpeedGround /= 2;
                    return;
                }
            }
            left = (p->moveState & MOVESTATE_FACING_LEFT) != 0;
            if ((p->heldInput & (left ? DPAD_LEFT : DPAD_RIGHT)) && ABS(p->qSpeedGround) >= Q(5.0)
                && ABS(p->qSpeedGround) < Q(9.0)) {
                p->qSpeedGround = left ? -Q(9.0) : Q(9.0);
                if (p->moveState & MOVESTATE_IN_AIR) {
                    p->qSpeedAirX = p->qSpeedGround;
                }
            }
        }
    }

    if (p->moveState & (MOVESTATE_GOAL_REACHED | MOVESTATE_IGNORE_INPUT | MOVESTATE_IA_OVERRIDE)) {
        return;
    }
    if (p->moveState & MOVESTATE_IN_AIR) {
        s32 cs = p->charState;
        if ((cs >= CHARSTATE_GRINDING && cs <= CHARSTATE_WALLRUN_ON_WALL) || cs == CHARSTATE_LAUNCHER_IN_CART
            || cs == CHARSTATE_POLE || cs == CHARSTATE_HIT_STUNNED || cs == CHARSTATE_HIT_AIR) {
            return;
        }
    } else if (p->charState != CHARSTATE_IDLE && p->charState != CHARSTATE_WALK_A && p->charState != CHARSTATE_TURN_SLOW) {
        return;
    }
    dir = p->heldInput & (DPAD_LEFT | DPAD_RIGHT);
    if (!(p->frameInput & gPlayerControls.attack) || (dir != DPAD_LEFT && dir != DPAD_RIGHT)) {
        return;
    }
    if (!p->modOn && gRingCount == 0) {
        return;
    }

    /* B jangan ikut jadi serangan */
    p->frameInput &= ~gPlayerControls.attack;

    left = (dir == DPAD_LEFT);
    if (left) {
        p->moveState |= MOVESTATE_FACING_LEFT;
    } else {
        p->moveState &= ~MOVESTATE_FACING_LEFT;
    }
    p->qSpeedGround = left ? -Q(9.0) : Q(9.0);
    if (p->moveState & MOVESTATE_IN_AIR) {
        p->qSpeedAirX = p->qSpeedGround;
        p->qSpeedAirY = 0;
    }
    p->isBoosting = TRUE;
    p->boostSpeed = playerBoostThresholdTable[p->boostThreshold];
    p->modDash = 1;
    p->modDashTimer = 0;
    gCamera.SA2_LABEL(unk8) = 0x400;
    CreateBoostModeParticles();
    m4aSongNumStart(SE_221);
}

/* warna biru Sonic jadi emas, untuk gerakan yang tidak punya sprite khusus */
static void Mod_Gold(Player *p)
{
    u16 *pal = &gObjPalette[p->spriteInfoBody->s.palId * 16];
    s32 i, j;

    for (i = 1; i < 16; i++) {
        s32 r = pal[i] & 31;
        s32 g = (pal[i] >> 5) & 31;
        s32 b = (pal[i] >> 10) & 31;

        if (b > r + 4 && b > g + 2) {
            for (j = 0; j < p->modCount; j++) {
                if (p->modIdx[j] == i) {
                    break;
                }
            }
            if (j == p->modCount) {
                if (j >= 4) {
                    continue;
                }
                p->modIdx[j] = i;
                p->modOrig[j] = pal[i];
                p->modCount++;
            }
            r = (b + 6 > 31) ? 31 : b + 6;
            g = (b * 3 / 4 + 4 > 31) ? 31 : b * 3 / 4 + 4;
            pal[i] = r | (g << 5) | ((b / 6) << 10);
            gFlags |= FLAGS_UPDATE_SPRITE_PALETTES;
        }
    }
}

static void Mod_SuperSonic(Player *p)
{
    s32 wasInAir, inAir;

    if (IS_MULTI_PLAYER || gSelectedCharacter != CHARACTER_SONIC) {
        return;
    }

    wasInAir = p->modWasInAir;
    inAir = (p->moveState & MOVESTATE_IN_AIR) != 0;
    p->modWasInAir = inAir;

    if (!p->modOn) {
        /* ring >= 50, sudah di udara, lalu tekan loncat lagi */
        if (gRingCount < 50 || !IS_ALIVE(p) || (p->moveState & MOVESTATE_GOAL_REACHED) || !wasInAir || !inAir
            || !(p->frameInput & gPlayerControls.jump)) {
            return;
        }
        p->modOn = 1;
        p->modFrames = 0;
        p->modCount = 0;
    }

    if (!(p->moveState & MOVESTATE_GOAL_REACHED) && ++p->modFrames >= 60) {
        p->modFrames = 0;
        if (gRingCount > 0) {
            gRingCount--;
        }
    }

    if (gRingCount == 0 || !IS_ALIVE(p)) {
        Mod_SuperEnd(p);
        return;
    }

    p->timerInvincibility = 2;

    if (p->modPose == 0) {
        Mod_Gold(p);
    }
}

/* Sonic biasa kebal selama boost, kecuali terhadap duri */
static void Mod_BoostSafe(Player *p)
{
    if (IS_MULTI_PLAYER || gSelectedCharacter != CHARACTER_SONIC) {
        return;
    }
    if (!p->modOn && p->isBoosting && IS_ALIVE(p) && !(p->itemEffect & PLAYER_ITEM_EFFECT__INVINCIBILITY)) {
        p->timerInvincibility = 2;
        p->modSafe = 1;
    } else if (p->modSafe) {
        p->modSafe = 0;
        if (!p->modOn && !(p->itemEffect & PLAYER_ITEM_EFFECT__INVINCIBILITY)) {
            p->timerInvincibility = 0;
        }
    }
}

/* pilih pose; 0 = pakai sprite biasa */
static s32 Mod_GetPose(Player *p)
{
    s32 cs = p->charState;

    if (!p->modOn) {
        return 0;
    }
    /* sampai finish: acung jempol */
    if ((p->moveState & MOVESTATE_GOAL_REACHED) && !(p->moveState & MOVESTATE_IN_AIR) && ABS(p->qSpeedGround) < Q(1.0)) {
        return 2;
    }
    if (cs == CHARSTATE_TRICK_UP) {
        return 5;
    }
    if (cs == CHARSTATE_TRICK_FORWARD || cs == CHARSTATE_SONIC_FORWARD_THRUST) {
        return 6;
    }
    if (cs == CHARSTATE_TRICK_BACKWARD) {
        return 7;
    }
    if (cs == CHARSTATE_TRICK_DOWN || cs == CHARSTATE_BOUNCE) {
        return 8;
    }
    /* tiang, pegangan, rel, dll: posisinya khusus, biarkan sprite asli */
    if ((cs >= CHARSTATE_GRINDING && cs <= CHARSTATE_WALLRUN_ON_WALL) || cs == CHARSTATE_LAUNCHER_IN_CART
        || cs == CHARSTATE_POLE || cs == CHARSTATE_HIT_STUNNED || cs == CHARSTATE_HIT_AIR) {
        return 0;
    }
    if (p->moveState & MOVESTATE_IN_AIR) {
        return 3;
    }
    if (cs == CHARSTATE_CROUCH || cs == CHARSTATE_SPIN_DASH || cs == CHARSTATE_SPIN_ATTACK) {
        return 0;
    }
    if (ABS(p->qSpeedGround) >= Q(0.25)) {
        return 4;
    }
    return (p->heldInput & DPAD_UP) ? 2 : 1;
}

/* TRUE kalau sprite biasa tidak perlu digambar */
static bool32 Mod_DrawPose(Player *p, Sprite *s)
{
    s32 pose, frame, i, t, speed, x, y;
    u32 flip, attr2;
    OamData *oam;
    Vec2_32 pos;

    if (p != &gPlayer) {
        return FALSE;
    }

    pose = Mod_GetPose(p);

    if (pose == 0) {
        /* keluar dari pose: muat ulang gambar dan warna asli */
        if (p->modPose != 0) {
            p->modPose = 0;
            s->prevVariant = -1;
            UpdateSpriteAnimation(s);
        }
        return FALSE;
    }

    if (p->modPose != pose) {
        p->modPose = pose;
        p->modTimer = 0;
    } else {
        p->modTimer++;
    }
    t = p->modTimer;

    switch (pose) {
        case 1: /* diam */
            frame = (t >> 3) & 3;
            break;
        case 2: /* acung jempol: sekali, lalu tahan */
            frame = ((t >> 2) < 6) ? 4 + (t >> 2) : 8 + ((t >> 4) & 1);
            break;
        case 3: /* loncat */
            frame = (p->qSpeedAirY < 0) ? 10 + ((t >> 3) & 1) : 12;
            break;
        case 4: /* jalan, lari kecil, lari ngebut */
            speed = ABS(p->qSpeedGround);
            if (speed < Q(3)) {
                frame = 13 + ((t >> 3) & 1);
            } else if (speed < Q(7)) {
                frame = 15 + ((t >> 3) & 3);
            } else {
                frame = 15 + Mod(t >> 1, 6);
            }
            break;
        case 5: /* atas: pose naik dulu, lalu beraura tegak */
            frame = (t < 12) ? 10 + (t >> 2) : 23 + ((t >> 2) & 3);
            break;
        default: /* 6..8: depan, belakang, bawah */
            frame = 23 + (pose - 5) * 4 + ((t >> 2) & 3);
            break;
    }

    p->modGfx.src = sModTiles[frame];
    p->modGfx.dest = s->graphics.dest;
    p->modGfx.size = sizeof(sModTiles[0]);
    ADD_TO_GRAPHICS_QUEUE(&p->modGfx);

    for (i = 1; i < 16; i++) {
        gObjPalette[s->palId * 16 + i] = sModPal[i];
    }
    gFlags |= FLAGS_UPDATE_SPRITE_PALETTES;

    /* gambar di sheet menghadap kanan */
    flip = (p->moveState & MOVESTATE_FACING_LEFT) ? 0x1000 : 0;
    if (GRAVITY_IS_INVERTED) {
        flip |= 0x2000;
    }

    attr2 = (((u32)s->graphics.dest - (u32)OBJ_VRAM0) >> 5) | (((s->frameFlags >> 12) & 3) << 10) | (s->palId << 12);

    /* i = 0: Sonic. i = 1, 2: bayangan saat boost, berkedip bergantian */
    for (i = 0; i < 3; i++) {
        if (i == 0) {
            x = I(p->qWorldX) - gCamera.x;
            y = I(p->qWorldY) - gCamera.y;
        } else {
            if (!p->isBoosting || ((gStageTime + i) & 1)) {
                continue;
            }
            GetPreviousPlayerPos(&pos, i * 3);
            x = I(pos.x) - gCamera.x;
            y = I(pos.y) - gCamera.y;
        }
        if (x > -32 && x < DISPLAY_WIDTH + 32 && y > -32 && y < DISPLAY_HEIGHT + 32) {
            oam = OamMalloc(GET_SPRITE_OAM_ORDER(s) + (i != 0));
            if (oam != (OamData *)iwram_end) {
                oam->all.attr0 = (y - 32) & 0xFF;
                oam->all.attr1 = ((x - 32) & 0x1FF) | flip | 0xC000;
                oam->all.attr2 = attr2;
            }
        }
    }
    return TRUE;
}
#endif
'''
ON = "#if (GAME == GAME_SA2) && !defined(COLLECT_RINGS_ROM)\n"

sub("    CallPlayerTransition(p);\n\n    if (!(p->moveState & MOVESTATE_IA_OVERRIDE)) {",
    ON + "    Mod_InstaBoost(p);\n#endif\n    CallPlayerTransition(p);\n\n    if (!(p->moveState & MOVESTATE_IA_OVERRIDE)) {")

# Super lebih cepat: kecepatan lari lebih tinggi, akselerasi 2x
sub("    p->deceleration = playerBoostPhysicsTable[boostThreshold][1];\n}",
    "    p->deceleration = playerBoostPhysicsTable[boostThreshold][1];\n" + ON +
    "    if (p->modOn) {\n        if (!p->isBoosting) {\n            p->topSpeed = Q(7.0);\n        }\n        p->acceleration *= 2;\n    }\n#endif\n}")

# Super loncat lebih tinggi
sub("    rot = p->rotation - 64;\n\n    accelX = I(COS_24_8(rot * 4) * jumpHeight);",
    ON + "    if (p->modOn) {\n        jumpHeight = jumpHeight * 9 / 8;\n    }\n#endif\n\n    rot = p->rotation - 64;\n\n    accelX = I(COS_24_8(rot * 4) * jumpHeight);")

# kode mod ditaruh sebelum fungsi gambar pemain, dideklarasikan sebelum Task_PlayerMain
sub("\nvoid Task_PlayerMain(void)\n{", "\n" + ON + "static void Mod_SuperSonic(Player *p);\nstatic void Mod_InstaBoost(Player *p);\nstatic void Mod_BoostSafe(Player *p);\nvoid DoTrickIfButtonPressed(Player *p);\n#endif\n\nvoid Task_PlayerMain(void)\n{")
sub("    sub_8023748(p);\n\n    // from boost_effect.c",
    "    sub_8023748(p);\n" + ON + "    Mod_SuperSonic(p);\n    Mod_BoostSafe(p);\n#endif\n\n    // from boost_effect.c")
sub("    p->timerInvincibility = 0;\n    p->timerSpeedup = 0;",
    "    p->timerInvincibility = 0;\n#if (GAME == GAME_SA2)\n    p->modOn = 0;\n    p->modCount = 0;\n    p->modPose = 0;\n    p->modWasInAir = 0;\n    p->modDash = 0;\n    p->modSafe = 0;\n#endif\n    p->timerSpeedup = 0;")
sub("\nvoid SA2_LABEL(sub_8024B10)(Player *p, PlayerSpriteInfo *inPsi)\n{",
    MOD + "\nvoid SA2_LABEL(sub_8024B10)(Player *p, PlayerSpriteInfo *inPsi)\n{")
sub("(gStageTime & 2) == 0))) {\n            DisplaySprite(s);",
    "(gStageTime & 2) == 0))) {\n" + ON + "            if (!Mod_DrawPose(p, s))\n#endif\n                DisplaySprite(s);")

sub("if (dir == TRICK_DIR_FORWARD && character == CHARACTER_SONIC) {",
    "if (dir == TRICK_DIR_FORWARD && character == CHARACTER_SONIC && !p->modOn) {")

def sub2(path, old, new):
    t = open(path).read()
    assert t.count(old) == 1, "tidak cocok: " + old
    open(path, "w").write(t.replace(old, new))

sub2(B, "if (gPlayer.isBoosting || (gPlayer.moveState & MOVESTATE_BOOST_EFFECT_ON)) {",
     "if (!gPlayer.modOn && (gPlayer.isBoosting || (gPlayer.moveState & MOVESTATE_BOOST_EFFECT_ON))) {")
sub2(C, "(gPlayer.moveState & MOVESTATE_DEAD) || (gPlayer.qSpeedAirY < Q(2.0))",
     "gPlayer.modOn || (gPlayer.moveState & MOVESTATE_DEAD) || (gPlayer.qSpeedAirY < Q(2.0))")

# R + arah bisa dipakai dari loncat biasa
sub("    s16 maxJumpSpeed = -Q(PLAYER_MAX_NOT_HELD_JUMP_FORCE);\n",
    "    s16 maxJumpSpeed = -Q(PLAYER_MAX_NOT_HELD_JUMP_FORCE);\n" + ON +
    "    if (p->character == CHARACTER_SONIC && (p->heldInput & (DPAD_UP | DPAD_DOWN | DPAD_LEFT | DPAD_RIGHT))) {\n"
    "        DoTrickIfButtonPressed(p);\n    }\n#endif\n")

# duri tetap melukai saat boost
SPIKE = """
static bool32 Mod_SpikeDamage(Player *p)
{
    if (p->modSafe) {
        p->modSafe = 0;
        p->timerInvincibility = 0;
    }
    return Coll_DamagePlayer(p);
}
"""
for path in (S1, S2):
    t = open(path).read().replace("Coll_DamagePlayer(", "Mod_SpikeDamage(")
    i = t.index("\n", t.rindex("\n#include ") + 1) + 1
    open(path, "w").write(t[:i] + SPIKE + t[i:])

data = zlib.decompress(base64.b64decode(BLOB))
words = struct.unpack("<%dI" % (len(data) // 4), data)
out = "static const u16 sModPal[16] = {%s};\n" % ",".join(map(str, PAL))
out += "static const u32 sModTiles[39][512] = {\n"
for f in range(39):
    out += "{%s},\n" % ",".join(hex(w) for w in words[f * 512:(f + 1) * 512])
out += "};\n"

t = open(H).read()
assert t.count("\n} Player;") == 1
FIELDS = """
    /* MOD */
    u8 modOn;
    u8 modFrames;
    u8 modCount;
    u8 modWasInAir;
    u8 modPose;
    u8 modIdx[4];
    u16 modOrig[4];
    u16 modTimer;
    u8 modDash;
    u8 modDashTimer;
    u8 modSafe;
    GraphicsData modGfx;
} Player;"""
open(H, "w").write(t.replace("\n} Player;", FIELDS))
open("src/game/shared/stage/mod_sprites.h", "w").write(out)
open(P, "w").write(s)
shutil.rmtree("build/gba", ignore_errors=True)
print("MOD SUPER SONIC TERPASANG")
