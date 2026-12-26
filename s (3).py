import base64, struct, zlib, shutil, subprocess

BLOB = "eNrtfV1sG1eW5u31NCQLavZc0JYjiVIAAXkYo8cwcd0oxdKLYQ4W4+Sh0z33oRqEF3oRsMBYsVE9KK3jBwd6EKFt7MidJbBscAXKlmGlHGggyEAaYR7EKFw3kxq1/eKntZcKYAE2pNLqoYPGYmHud+6tIku/nmxsS3LqwEckq4o0z6l773e+c+69ZGwPxZRyt9OH2YGR+fqzfC7H5smu89CqzEkp3Txez+fxOufmTPkzHCL9BFqRMFJmoXgi8QQuOfx7qd6WTWfpzFbJ0XtaGSvvD9u9jS8XXdidw5MJRk+kmfUmZHbelFm44StTPu7JmY+P53K5GQ9SkqbkabPMS7Kd/8lMdHS7f7r+L85iT48Xm3G8VpjJwnoApQo9gYdv8LCIhzyD3dWuWLVrYLVKPvi1E2M3e2LsY+gn12Ms/ZXHzJVlVvYGYwfAvnu+jdXtTnK+tNg2sHS+675nDi2VylWPD7Bq2zJ7VotV+Xrs8cqD2MrKhZi34jFvaJk9GvwJqz6M4XSNDb3Pf8oOuLzPB2K1GmmN1WprrPZ+jHUvwVn+na0OrsNQnKzikXVDq3xrn2Lsp77GfI0kkgMtOQ1yu2F/9qBh/zYxgJsm7KfnaclywH/5uuF/Ve4WA0gf/2FYFm74Kg/8Rwyg8D+XW3ke/rMDgP/VXYMj73n478Z+7XhehP8R/kf4H8kPRebzpo+LO4QHTOPiwZI8vvY82WTSCx0bEO+fN3VUkCNcrwtcIAPcpycunvwMOPmz3/vBQXp7/6jYCEFAVu43RKy6Ae+vH/EWTeUDGOea8iYccAJemJnIuStEfrOlrGy/Js12BAEJnpbX1/PlnqXS/z3+f5zFmR6cR5BThpn0wSVfD1geYHf8n3nq/dqL+H+E/xH+R/KDQX+C9/S23Dngtz4uHhSDQsp2tCmbyxHkA9ZllXIfxI5haF4qbixzLp3EWQQBkoKAUH3kcCgnQqryBvunQEKQ7DZinjD65WCDm3MR7JDx5IGJXO4J4oIVig5kGTa3p80sT2ezvJT9ipdkT8efzOPXu92Znn95ijcwaZahrUy6OhZIQP90cMbB3fHfeUolAO/m0wj/I/yP8D+SH4hE+f8o/x/l/7fJ/3vA/xnPXPGelr3q0A6fyR7wGHsIGD34+M+8lRUEgjvg//L9JbbcFWM4VcfMCP8jieQ1kGj+XzT/73vN/7u3euD5v5r/57GbPTPexz2eA/7vpb9C11jB/VWe7WpjXleXN9Td9XToQZvnLQ/qCEBLbBs9YPjPgP8s4v8R/kcS4X+E/9vj/72fYHS4/xPWzZdY7j8uM4nxsnxhX4wELwv/PeB/7B8fxNj/xP/wj+B/KzD36cEb//6N+B/O/4fxf99LhP8R/kcSyXeTKP9P+G/uiP/AfhfYuf/5//fL/x+Hf45/JcveovwY+L8S4P8J8H9P5f8fstZ7Sz9p7eq639rdzdnQKq/eH1ytcpz3No6EP9mbsbG6a3D0/Pw/4b9zE/HOdvjvxLYBgwj/I/yPJJKI/x90/v8a4P/34/8O4f8Xsnz8uvkx9BPg4eJ1p47/O+T/q4D66n2trwX/j93smXE+Rgywlf/f+xFwYdl7NNTldD185HWvduP9wAivjhMU99wP6SuOgyL8j/A/kkgi/h/x/+/M/5+D/+wA4P/35P+LsQj/I/yP8D+SSF472WZMRGyQ9+MBvS/AxrNsYzxwQGys7oQBwOx8uRURUMV1g7WPE7T+kXI/3iIdUusfaa+Dyu+giA5ytPCRJj+UNsaHuRz5pJXRngDZVq37RBa38YF+Pp9X+Z+JnCmfejn5lHted9vSStv9JWfg/vmeLE/LLC9B102Pr+WPd7xZmulx1JpAAoGjsLG9Ve978KdQDHRQMMDz5HXcfW8ed58xl+LCZcbW7rP/XeOAu/dnYnTUQ5v3WP7ximcuzgwhOupeGowNeWuxDe3pIQIbDuzs4jGlDw7C/IhugH71Qw58fwMv/sLYo3X4YJ3OUPt4NrjGhr6txbzB2toa/WH4A7fV4JdvN9V+9nCO56tKHkYSyesv8/kcQSLG8vM78vuDtf/BjjKBMe78YcqEVNzzAfb7ex+wqsZ/HM/S1gdlxABlxADlHlOlRigG2JIT2hQD7B/sr2Ioqz7V43q1DTpAwxtFPbTrkwf854s52bbkmfeXVrz73u+feK7ZQzHObjEA2XigY4D0zZ5W3Nd5T1b0ugVviVUV9r8JrS3CGPl4hU1AzcUYe+zFgIAeW/JmvGeD3sBOH0u2Lx2I6DiM/Q3cD04PfbvWtvxtbWgNT2re0GAtVvXW13DRms4RIMxhA9DViPtHEsmBQvltj45LOS7VXniSueaWFD5hXFATSD9ng5/x/bQgvkrcTs95YBv2APRc5uYqeVNWpC75KPEW85LyIL+T2fHrpjR7qOIBzKcYoB2Y2L5kyvb1dNZsbdQ6Kr5/6HmwF+D+udde3o8FGtTmntc2j/sMMx8jBjiRy1U+8dwVr+r1/O5Ejzcz4+Xeauf5oxO81E5w39NzndY8eCue9/QbYH9PTNtbx3vvIXvUxmMPBrpiD/hQzOvaBwh4gd+/19bFq/cHuqoPlu4zL+Zt5P/uWzFWvQk1Y/Pu+RD2eTi5TDZe99d1PKGczkQrOz/xhJ1fXGGPacGHd7ARr/rtm/+9uv7m/6iu/y9e/bDmVdf/soZwYK36YdtQdb1GZQ/2COD+DGa+Dx0E7td8/bb2GqB9N4wItPrtltmsQ3R48ODf50giiaQx7EEf+VyncRBdnGqfj3jMG+ha5V0Dg8vbvHG82jouvbKU1d9tnR+Sy7mtVC6g9ZFUTdjuP2/1Y4Xcy4+PPK2a6293wcDgYOzCA0DdBZjqzeDS44gRTiA+KnyDF9fnf6njwW5TZqG5bjMrn+FxxczxTyb4mzK74sm/cVmuJ98q30q3Zk2zwq9J0hx/L2t6OyRQX9x+ScRZu/3a9BDVp7+lYTvAccAUA2eN1Za6SrV1PvHmOl/M1C4sP/vLGpisGtNPUNIfoay3kq1ej6U//jWbp1qA2ivb87551v30xDfezMrxnsdfeR4sz2VzrRMr+dZqDLEANyvmRC5vPl2p5hafMC/3BPe1onUCN5hiQYoPZZlijf2IIfPBrdieD1Rbd51BUvWiDHkkkUTyw8B/leBcHDe9srkD/ldaNfarX1Co7IR9lDdfeflD53fF/3ng/4SaB/j98D8HNQn/d8P+FzM/9JXjfx74XwX+swb+r+SerjBvMcB+4D5hfxW3f39jf4D/8zvC//Pwn1UjYhxJJJG8lhIeFPPjeP0LPPnFYeiPGUtnqaagRdVFVE0kS8spfhwslti/plFY8Cy20VSlMGU+q+cLXOBpWXHHpVofKVlorUgulzPVvAhT14qCiMeXoI5ikl9+7Kv6XQhG8+la1RyJni9eSlzX3YgJnq2x7rU1ymN3/3Nt8MM3BpZqvG2itjZ0vo7+93gb6+JtMejK0INVz/OGsl5sBffWrMLeZRhxAYZemJDmA2/CXO3x8hMz3yzKx44nj39Bt/malO3c13XpdCx93HN9feabE151puf6W4BPqhGlQ1ryw8gXE/59T/ytenm2y++C3OxpZW5rhP+RRBLJDz0aAC/88bwJIJtXQLZp/oNeG3FY/VYioOPH4/t6giRlO4bW9Ngfxn36fUiN/YSNLiAe+J5Va0LmadYnIpzD8/K8zJnARtozQf0O5Cb8D16ZQWxUjwFAN3PAfvk7xt764uUYtiEGqD6rIQaoqRjgv6gYoIQY4DxigEXEADHCfa+btz0k7K96Q0CzlbIXy5vAf4p5FPZDH3jSXL0+YXrHvXzuO+C/fOn4jxhnlxjgueAc4X8kkUQSya5yuMFh1Q8m6zmQh7e9bkMeYD/Df/fShoE8wHziw0qBiYDACmE8/f7jIvFhF3iIJxcWXfMBcLEVsUG2wf/ruB/gYtgvAe8n3H+r0srM/AudALGZ+5N61fW1WPefa8vrR9/kkrct1Qa7gf3e4tq3Q8tUF4DZqlYQmyesPDz/hOXn5RMvvUjrQBbz8m9h44mneP5NVj45PmGaM15ePvYW5fHr3s0ewv8G7t8E7h8H7h/v6bk+09PTU51xnqbdBu7TfI+Kj8lPXxhqVmu7/fLQ8/+b3fH/+PXn4n80OEQSSSSvi4yHdPtYgDYLpGTA4e3HTRUbAPr3bfrfx37Cxq2D+cYYwMxWVHpfrQmpxwAm4X/uwoRJx36cM2k3qF3wn3CvDB5MuF/W2C/zhP8vF/uBbc+2xf7B2nLtffyltQCIcWKIAWKstaqwfyU/vyjdtEe1DkA9xTgUA8wQ/oP/myf2G/6zZ7ulEp6PztUI/yOJJJJIdpN5pfN6upRL6rL5shu+hPL/tCbST5PrfZWfk1PYGyFo/DbmrVLuOGRdoPcezrPugX+ttt3/13kXNrpA63lZqczLbI72C6jkZT7nyrLrpl0EAPoYYoFcOij9m0EhIFz7V/V/V2O/dF/Y/giE/Y/w8FCvVHtEz7v0PjbdtYfda2urXbWhR+u1pa4/15bWjw5ckwPvIw6oemR8ta1tMfZo6ckK7XS4coF7j3hbluIeaBWxgXTpLup9oRbNrFz2cuaFHi9/wXO8B7LCfGPNUB1g/SZigRnEAp7T81RmXVxTZhLGmptigBeU//9+H+PnP3Y6vYrvvbjbffKi/H8kkUTyAxAaB915CUKUZ647z9Kuu/kSvTeS2kJRzY3ba6a/E/+ndVuPuuv8X1kGzQP788D+PGE/YSPZ6KbLufl01m1NyywVAwjrczmKASom7R+tjyHeyREMbsT/eu2f9kgA8MlAaS39Vvf9/0gD+6sPH7Hqah37CRuB/d5O2K/fPbkIZzyBR57QxgZZ7wI3EQNUu7SWCf/9vSEpEFiEkcse8P/Ede+Ct/hc/M8S9tN8hwp7Sfj/PQUxzm4xwAPg/2rrLnWECP8jiSSSgyU+Z4zW/0fr/6P1/yxa/x9JJJFE+B+t/4/W/0fr/78D/kfz/yOJ5LWS+YaOl7cbu+ngW67b+tYvZfl5ILuPhJbuEx5J2uQYL0nLzJRlU+N1aAWbqdLYzJXyraybkO3rz7Kcc9nOJ3HiOC4I9CaB6gyBCEZB2iuWHuk3YwCeas/YvRfTzzhvYdvjyg+wcT4PTfsKfwDvEcNUVM2a/ALHVBTky6xnyscnTPnkuvnY+8YcejAR/s2Xr6DH8d+c+HeM3fwCjv7qADR2jX7jum1sLUg8eXBhtZsvLXcPPlgc4vdj9/iAx7qg91YprpqgHhDk9tMxrWZM95HHr8VwsHieectmda3Ne/bs/QGv9uZydf2NJdb9z+us+mGtlW3/uz+vz28BqN883PK7CIGs1WNMxtajbYIjOfhCY2Dax8vcdhcQmvQQ/ssDhf/joRigEQeMy+z45tXrVM4tB1n8g47/4zrO0bsWtWo3zI9r+xEV0BzFvL+3z0bsH0dLGN8O/6WcuS69E08fD64eePyHjSZrHQdUm4/ZvLuy+fTQwwcTnA9NDAyuum18lXXx5eo9KFuNeay6urgT/mfZfvn96++bQVo9X60NpZ/VhpaG1mpt1We1AWA/Z9Ul9ZtBwe8/UD9YDrWFABdfg1ThjtjPfNxX2B/8JlJUDonkYNN/YkQYuubf0ro1OKBl2xVQpV/KnWdw7/P4P4gFoBXgXlb+AjhnhvEf/J/AMOvmnwD+ZwD/JwD/PYB/4J/SHsB/TwvTWH+d6d+JCXT/4L+KdbZNAKjkQLqO/ZLpdX5ktotQYAXGD+GQIxX+Z1fSMuel5WMv/fjEU2/m+vkHPZ7cjP89+F/IKce/0DHAPjB/1zmYslJ9gJGbQweB9pw2BMThLug9On9hddxcWp5PP4ix+fsx9mQgNr4yEGutruo2dJ5inPp8RuL9Ie6/8lqMB54JrC/DNV71GV/qrr3vddcQAL139FvW/R9qwb1fDuH/T/3nz14L+H+vtlsOgBywBoPX6DeRvOj3giM5+AGAyoPOv0W72PRsPkkgQvPWXJfWNR1Y/A/FADnJxrOEfdlfhPE/qyd8vwb4/4tNOs5CxV7awI9+05A2LGzVcUDWzwMgBqisEP6bIfynxe95OfON5/WcH/zbpwcA/5W9uR3xPzc/dJhVuZ4jQb+L3MB+EtB/kw8tpgdX2TxfHa/wZdfly+z8wxjlyKrlLfgfwv4DmgqubsC46sRj1n1+pdq2NOS9yZ+t15afrb85MNQtB96vrv95bTP2r/nPg5z4gZfuP9cA/eEYwNuM/2oHRk/bHOF/JK+L2Da7uOPJq8O2IeJ8x/dmGONJ+0V/pULj0SmwguP4L1sc5jhOYWzacezRzGXbygwbYtgyBE5eLDgtRmbaEcPitBCWEMIIqbCFPmjbMEhYhn5FqoVzrYIbgifjnF9BLPCfOC/9k+DXjnIYyXn7Ahc/d42Pyq74FdTMugL4afj1kSZosukw/PFPjPOsxblU1YQEdDsjD0E53sQv0Sun0LC7hZ7B5qvNjI1NF9jVTK9lW5dH7VHHyWTYmJ0pXDZGHFuMjNnCGjMMaxjmOb3QYQH7yYaFfiFcVyyUXJHAI4nbL0q8ZCc474eWEqUEdxM80b9A5391VMAgAYPwKAVPS5eXZL/LzXfPumkcykLl24gdssHyf382BeVTEtfkUfeazFbSMktxRmiyBT3Af03wyYfQS9BkExxD2qw12UQ2kq3KZmV7Cwu3AbKRbIXNC7A9wcbulhznj+7l0bsu+Wah9MdEIkNG8RJiViiMH9Y+Id+UrpA3cLsqaqF/TizkZRKHgrvvkhMq/W5aVhak/LsvpTy1kP47kViAzwTav+kvdvz7f5Cy/6zM9vf/V/5u/xG+II644t2zJZxqh3J8NM+ZZc7f/lXiWtlNpPE0C2f7Nvv2ku30+pLvEzQC1cbDbaD+qITaOLV1avPU9lUfYPSegnLUhrZuCdUHqC9Qn6C+IUSjvVPbt3WfsP0+QU2f5BLURtu/RH2A+kLQLwxqIzzB4QqlBr2BHIO/1DcSfINYNCYkm3SfIKE2TmYe2o9jHESNcRjrdjpP9tBYF0kkr5lcxfBg7HRy2B5tpl6+2wdYTS/8OwXjWkFDPnMakQEOO2NOwe4l7DOuQgtQ6sE0yjmXhegdGTY03tfBXzRlDD3u2XXAj/sawL8e27gt1Oh3SXRAj8T5jSMi/u9PYbhmQpy6JfgRh5+Z0ppKBToVfD1h/xUT/DdNPJ7CJyo90gHdbCC5jGCfH6KxxQ9tlN3h8b9lDMehTqZgDxvO2PSY40BHh4eHDcuAOaSE91qs0HMx1ydE8XMxN/u16CwWG3YmeSfnndDZztk4L3byeN8cnT8LG1P4woGeS83xyZQo8lSfKJ4TKRyDHjmHP6SbpONM6ohzBo445+vG00c0/h/y8Z+UMz8GUEo2KlvJ5o0Y6JBvhht381PY3umM/mHWcf5QdMb+UCTfzJXudHamyCg+WywWoUIb7Qd4s31xfrsIY6aKxXfwhcSn51JoIkXVKCDFvrnbt+/0Fc+l7sylUqeg4sa5U6Jj0jmtzgeGnDqbgj+gfWd5Hz5zVsTviD4xSTb6LqLmwPmpsx1oIh3npuI81aEwsSmkIT8c0vjvaDu1zartOxsCYr+tj6n23jtCfcCHft3ulATt3VZ9gPoC9QnqGyGpt3uF/obuGyJOCIh/l9ATLtEjjqEv6D4BmS06nFpOSAj4qWtR3+gIn1DvsZqEHcZP3dYvsUZM8GpFjXFXdzpLdtJY9wrHuEgieYUYv9MZm4aB+E6nKeTlYNm7xtYv5Su3APsLCgMLLS3hyPs0hkljLGPbY4YwMhiApg0a42yMeprfB2P6JuGN8S9OnAZjV5zGr0sB+6cHGv5ovDPiJXCcj6BpjIymEAt2E7+W7Odp3s9NnijJdtDdMlFeF4RRzSe3/ht89Z4FbT/E3zua5O9lOX9PcvDmbfk/DSkj9D4d8oz5Q36hHgM5Vy/DfPg+MwwbDSczahP+MwfGj4LYjmjqZjSSGBj9DcsPdXB0oRTkACzw2Lu8BAbHEwH3XyDuT2yZRnwhE/wjWRG/Are9BoPAaPsTafnuQkm6p1wTBLjCwe0TtA/QNX+TnFAOoN+UP0+Y8mgCXL8CzWptD3ixgLFJi3CA4oARygGQ1vkw2ahsJZsb2FfQT50xw6epZDNsX4APEuD/JSdz150GOaUcx9YcgOEGBB9GXsIBnndpJ0OZo51+DM5d4rH00Xl3Ib8d/y+5CZUTkjvw/xL4P1f8P8u1VhI5U5a5+RH4f4L7/D/ZyHeQzUntA/iCfEK+0W2cYj3V5gub2wq1cWrr1Oap7VMfoL6wEf9DovoA9W1L9Q1fLuk2r9o+D8W/3I8cVBRg+Jh/yc+HKaJPzuObWD4nu6gL2U39W47zQ/Ass/yea/ltvWkvxjimPBCnsW5Hfo8xLvPKx7hIItkX4cHu+L5L/l/3HftldGsaAzEeXs20OGMZn/o7DkiN4whRALcZu2xYw8I2ejHY1dMVmWGxHfpf3XAwaehhECN/3M+KqlHOjw3U+DeJxzM4dg6awsuk4GfiHfwcB53nHZOK7k4R5XVA/hwaH/hZ6BnwuTO/gR5p4mdSl6BEHo/sZKSqGWj4h42FaVZPfDtXYfAwDtkMA/5l2JmBcU4m4+DSaTtji1HKBxuGGFXAqCseiApwncYKA+TfEEVX5QA09zfA4PoC7j/rc//PlcdSHeJsakoQv4XOwSjReS7VhyefiaImteD1HcTtz2zNAXTAxkCnNBcOK0EBa9QACP+CPLjKhTeTjcpWsplsbxRCpsk3ZKOyFTbD9jkc6nQyf5jN2H8oXhafFinH8en2OQCVEf96zhB04J3PikX6vsXbqRTudDFIEL1TnHsH/P/2Zv5/w+lQ7WI3/s81/w+4P1wAX6WI/6O5THGf/ydD9nI/BtC5f/KNauMFqoGwsc25fxJq49TWqc1T26c+QH2B+sR2+K/QH32B+oQ+77d11eaTug9s6RtB2/dzYUGMQN9+Dvw/2afJvc/x1YVUKUMMcFrDvvBrCE313IalsTO5Z7x/X49xkUTykgXjqr1L/X60GTxEWLt9QhOz9yr8PcnYRXz3Y8H3v4h/cdhTMjbQDVPmczkO4pZN+vvxE8srgeNx2rg2m5NBdf8oBjSwUUse5UnQUv/3XI+6QblA1wcsPzPaKCBQ57cKTovAOC1uAHKDQivUdYlj+aUJsPax6RZnGEzdsG9lhDUKNUY3ZDZCj5TxdZwWMpOzN6DHOL+IIRUv+VVf6TUH56YiNGiYiVcgsu0gumRBWqonaiUjbV9ffhveEHmZ/UjvzpvlWVkGLS+XTWku4BDpu6Du/TgP2p7t52aZTFxYcN3EKZEAk04khHUXaruBCzi/Msr5bx2t/aMl3m9xV00p0HhjGyPD9vAtCk8y9jTrtW619ArbAVpPG5Y13bK5oo9XenYDWmgzayEb6/b6NpMvlE8uqpsM/vmuwD+3BI+XTn1Z4m6ins5w8+XEl24FJrj9iVIJ1/aTLvBSvwBJh7rCTVEuxM2577ru33/ZT5kRsWC6gruyQja6/Yagn0F2zTIXd82ELVy0GOL/C244eQ6bLfzn8Ac8VdJKNpKtZDPZTj4gX1yBT0rwDdnoz25Qtodmeqg2oNs4tXVq89vgjybfJXIEtX3dpy/GdZ/Aedwt10/JaxUWRbjCL+jjq8pjbsm18W2PldxEnKvEhhv0Cz1ZRBi4p0bJvQLFpWoSRb/Ku1A2ZQHfQKi5ImgT1AfQF6hPUN8ooY33o61Tm6e2T32A+kJQoqA2Hm4DLS96pFD+yOxSv0dr3jm9v5djXCSRvIra1w5RsT1K48VO55v3rvZF49oxDIfo1+H4xRYXDX5DpxgDUXSUF0C84njikDqp1CSUO5qoBuXKUzYXKesYT52CpkiPJMHqHGFlLorQDIGkr418KnEomgNwy7FGe0fq0wn93HsjawFCNu2w3hG7xQIeQJuhG4Y7x48VVJFXEThH4/9JH/OO6eL4xZDyM5pgTsIwcC+HnzvC+aSu06snuuRO7PwUHgSenPUpK3FScPApOn/D1z5oZ6AcdJUmDMwVi51CdMbxAOI31wl3FbmfLeb1mWAC7aVPJKF8jurmvntG7ZbpsWmaneCMjg47lmGNWg0PjTo+UQ2P/9MF0haWATaEbVWTAwI/nKzjf5H+X/wrzoLWz+L2cPqeSSifjRfPTXXOFadgwu2+eHIW18ZvQ2dxHqdx72c/40Vx2xFzRXB/ah0d/DYimbmUw8VtOAA2Uqk/lfqs6FD9fhIXiNtA0U5YPVcMN4WvAYmzAEp8pa87Z+GtWTXVYJRsJZvJdvIB+eIT+KQE35CNZCvZHPaB47cB3caprVOb3zpXjevi+2yQXkcfUHn9+vlO5SC+uQxPE/8QJnBRvJ1KFuEXfOPknNsprGJC2PQWxdkFTRYhI+AkMYubSia5xaJdLH5gUN/4GgfQItAscIKiY+oD6AuqT6BvlNDGP9BtfZraPvWB8PwENYkHr1uCOPkVjnHaf0lBY91O52mMa46AIpLXU3aLbTOI2nfOD9jNDEPjrrHxS+w3NA72Qv2+nbnLQH5O6rGt1BjpSu5FjEm5XI4T2yc2TLRf5wDSEsdlkODHn2NZ/JHtSUtmhSXl29CfW8HkADXp2a+OUpr0mD68QB4A7VGTJcLzC4gNgWfWx+EbNJZgoLPtDLDfmhYqFW+NbTaMKrwtLRoPMgUaES/SPK04jdWsF5hHfDje4MM0Az2UA3CV2TAtyAGEpGKCzhL/z/n8P6f5P/2C36/wZ6G8kf9fIf7fv+Am3gX3F1+C/1MFXfFtFWSJYyp26g8U3PdKBvBnBdxfFx+sMXs4ozDPzjhMjNCs+16/aG9Y0/7sxpZQDHSr2WGjcMBoRoU/mv/Hte3KB+QL8gl8Q/eYE+a+K75U/D8FYo4HHCshCHCJ/6d8/u8SL1fXl0raDEoRbOb/CXxKUpTMCi6RObIRdrvg/9zNy0S85L+PK+4fWicgBLi/Feb+arWBmoVBttK8jGGbfPAJfFGCT0rwDdlItpLNTpgD48W0PmD4bf3iDvx/IYTrqg9QX0DrUX0DvSHpJrbgv8rjU9+AY2QpQV+Vk9+0O2EbJTd0CxYiAS35iQDi/Vr1xJkG92/ML7B1zsymvtEPG6mtU5tXbR994EZ4kEEbn/bb/NbZDS99jGP+GLdjiT+pJks078UYF0kkL5dI28buta3k7vg+ureNn8bDuO7fxqTPkScJL4754xvImkOPxHWJ7TspnQPYzP8DbE/hT+oIB9fDY+qUUgxozfWhTc2QTlI2FJpUhXTlB6gYzdgblg36cwf1UF5oASVydHX2Voth3Zq2bDGKoXJkC/4T/6UBqRn8d5rWfRm8XgMI4f5FHxPVnPxGDsBRAzwlPfwcQEjA86e24//klrP4c2NK8/8gB9AH/i9OzxU7T4P7g/bHi/hjGXiwEQVZIk7a4P99I0n+QQbcPwOaSDlmUqqY3IJrMjQ/YYwWntEEBWt0GGw4A4QYxiE21kh7M8AgG0XYY+Mg4IJdjYfs5X4M4Of+yTe4x+CqReL/cz7/j/NiEfEJKe8j/i98/t/H54qICcD/k+DLc5o6z34mNvL/0/RKzML2ZDGVIhsdCydTDjWZDuNGEdZ2cktz/6KfD7LA/S1w/0yY+xM3JhuVrWQzbCcffAJflOCTEnxDNpKtZHOzUy+DKJ9kdAAQ3wn7ffyfo7twLMiRBLkRpvq2TRMRin3xUFos6ae8dE1/ruikZjvht8/hjK8/hz++pqL+17BpTvF/hLR9aOuzfRzeTUL7xOdQfxFFc537h0M+3PCAUH+ANk5tndo8tX3VB25RCUAnAaiNU1uffhm5/4M/xkXyYqUQpNbU80IhNJ9Yj76IQRGJqjXHiNTVmqMN9UmcRntlBXRb4mjO5rE7+HD1vKVl7y2m+UMOzRV3elnhss0c2y6M2aIwZgjmDIvploJjtTgZy7lsj47Zhj1sWHep/pnoF3fdku20FOCIgmHfcgzLnsbZUeAcacawMxk1fo9CR2C0fQtjtg2OZ0+3INxvEaPO3tsPll0YhvZaduG0IQoY29lpofKfxNan3UT/LdCf0T+6bxh3E38E2/kQWhILHAoaZE2Dv9y63A/yBr5mJeo8KAnOR6N/hsEfLbYxAptv0PgGvUHzrpp0deCVxEFh3XBOZ9ptI8hNGMEa70CTadA7ExZlwYHLV6D94iNouiJIwWS1K2hvgISveO3yK/CS3kzBCjZO0MO/5c+TUFBAJaKwhqXpxdl/0tdeX48FiqBtQ6VCkd+4v6Q9aR8T6bJapwGtLPyD7F84m8Vd/XIh2X/KTRKHx/0+BV3Au7+kqn/JfJvWOuR1TqU9njT0qpG6JnkFKiv4HxAnkY2HfB3x9VJIX4AEtr4RyhPU2wG/JCxlPdVFBC/Bdjce5yWDlNONzOcWTp2V/e5ZeUr8gzybkvLINSlLHE7hJv0ShpDybZr/kNM/7bxBsoY4puYD4hK8422u1nVU+pNl17XgvSuBnR+yxjz/V1k2RExUYvGNNSMdO8bV/KEy2dhuynTWlKV+KXl/VvJ0XnKXX6NWQjuAZStugvI//sqWulyT2faEnqdaX7OJ65nMNrFcMti/Y69F1Y52qx9tEIojrxow6OLo8HbnqePEudU8OqzvolqnzPZy/eZ3xn5dYaU1tQ38D/DbaWHqGP4UxpyWscym+myBLlAcrYU5menG+1tYaJF2wa/f7gf812ximhVshf0IAwS7CgwsWDYr9AIPh0cdQPuty4YYBdJlgJefFg3xaecHCOtnBc6CryJmxxVAy2F1BT23p/F6tJcMp/lLtu1jPwIBIZqZbbTg+T6wf0zjvcJ8mp03YtdXwekF3p19ijbOFY9Yc51fgtudgeI1p2NcL6azqA4qwC2NTr8gWvxciK9VjXuaabwnHW6y7F6rMUVQiD3MjagaCeH9RSjtfNBriE1rICiD+06nEKnPhJ0qWp9O9Vk37vSJs3c6xTt3OCnxvTkACMig6OyEAuxoAkAf74SXeID3TVT5hY5s3Dppe/sDDBh5MbYGdSBjExaS/rUu2PAkLUgDIHNuAw9pCTtNX6f9nM5NFW+kUp9B79w4m+q7IVJ9NOVBnBZFMUmTBmAsDJ7jSkXnZOpU57n6ModTFFrElQJZ7WP4aJtP4b9ITQkcEDxYx2mFMP9DX3/0ggb4HWI/nb+O66n4PuufBeYXAYOzgMBJQOBkvPhOag4NoK8oUkKcVYtS4mdSqTMcTuHKxqSeC+OkthP/0+OpIzyO62g/hN+kpjoOTTlOE1h+y6E9wPwNImCnIPyPbxMDcD7F9UoUup+Tp2HsaUoWnktxh5/R2TUYPuV06O08NsoZWtfCBT4FmtT7NuAwtIml1JqW/QB79fmjcbbNHNLN4K7nkNI3v2jvgP8WOhELVj0E+zcl2d7t4fRvBMGCfqDZpgqlaV11CN8LweZqYw74P8F7c8tlO3yWsG6a3tQMRYBg3ypcDbC/JQggCvXrWMbZD6bT/ikZ4P+wRauFWMHQetkWVLieJnRvAfY7hjHiZGwr0yvc39K8XijIrmEVxoRVcCzLGbYzCB5GaFOQ6V5wYsoDGGTjGLxljBLeo7tZLVrtW0xYYq+Nv0o8n/QkqUXz0Tfy3wWXaD4MdX8LLvRhQtzlfwTZc6mKDAeA8g/r2i0uplpoieb1Uw6ANom7oqYENvl6CNdA7Q38d7cv1/xisf7kJixUeLh1xaOexJBUmIjbe7dcMhbA/UtlpfFr5UT8PWi6wqGX3AXXAOG/wkH6SyVfOe8vJUrJuzyR3PLxcV1MwcfHLUBgMPYH/NfahIcvQAKsD3DwakgvJpO2TSvaknHSRirA364uGdf8P+/zf5f4fxz8n4P/85Kbd93+5LsLInkKpi743N/Va/4r4HoJ247HdWUI/0M8Ga/At+D+QvjAGGB9gIPNIW16sfd/W/HhP0h7lI7R3gZcc/+TcV7ibt4s7cL/YSaeJbislPK5nLmB+9NJ+vx8hdbMVJL0Wmb5pWyCK+7vuslDe4r9iv3yEqA+eTVcP6rXSOIb+X/a5//XyjleKsNfCdq3wZW5RHIL9zdpfo3y7SFoUzvnzTh8WMq3mWy/xNppjWNyX1R562s9d2gfel+TYG0NzR25KniwLrJRMCLcp70pLcbB74K6CCX4Rvc/7w/zf3qkNdUqxx/i74D4wpii9QzEv+WqPc0a+z6qBce4gHB/usDG7OYCFbnGNs/ZbdEfzjKqfrcf4L+QKThjRgEUHvwfPNgyGEhKQZBaYsyxQfFHM9Z0xrAyw1S6s4v/2bCokErUeNR2pjPDzrCVGUOQkDFsOzOsLlS5AMfIIJyypmn9GxT83zJuMFAs2lejBZC59wkAfBHa5gyhT0Px+qofF8wVZ405lQN4Z1YUzyRAdO9Ai1YnLxrFzllapidGNP73QWeFntv+ddIy3D4CeZvWUENHQkqvRbO/PHBP4p4A/07Wo5cAmP2qfMDS5+7MitnU12J2qk9M3imC+38A7bPeuSPA/8Xns0XR16lK3sm5WZ78NKl58FwcfuMqAXJI7b6TBAhyPT9C7yG7c/7jJeHfyZD+daCNqCdJMY9W7ucDaPK35v/nfP5fJP4fB/+Pg//zyeK5z3DX+0CQRSdc5XP/2/X5FKmOUNwTp3TCFHHhKR6nfEBcb2DEwjWAQz7v/9GL4/+BrSe3qwXVi/74crB9DrevSGV/6CQpB/+f3ZX/E0Pu4KmpyW12d6QFEVzvZaCuI5/wOC5PgvufdhyeDOw8tKkO9Ko6BqB+Epo8GcyPiCvuDy58jOaPxjfwf5o3Q/z/zFSKT5JpHVzPj+nYjvun/LmUl0iPIA7Aob9KpU6x1JEmduoSU/sc74cEANth7WiY38d5aA5JL0Uuw6Ob+H8y2MMhzkf8szqGf5m8//8BTvruiQ=="
PAL = [0, 32767, 20479, 19455, 13247, 1023, 26425, 959, 831, 767, 2719, 506, 375, 14798, 334, 2171]

P = "src/game/shared/stage/player.c"
H = "include/game/shared/stage/player.h"

# selalu mulai dari kode asli, jadi mod lama (m - m8) tidak bentrok
subprocess.check_call(["git", "checkout", "--", P, H])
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
    p->itemEffect &= ~PLAYER_ITEM_EFFECT__INVINCIBILITY;
    p->timerInvincibility = 0;

    if (IS_ALIVE(p)) {
        if (p->itemEffect & PLAYER_ITEM_EFFECT__SHIELD_NORMAL) {
            CreateItemTask_Shield_Normal(gPlayer.playerID);
        } else if (p->itemEffect & PLAYER_ITEM_EFFECT__SHIELD_MAGNETIC) {
            CreateItemTask_Shield_Magnetic(gPlayer.playerID);
        }

        if (gMPlayTable[0].info->songHeader == gSongTable[MUS_INVINCIBILITY].header) {
            m4aSongNumStartOrContinue(gLevelSongs[gCurrentLevel]);
        }
    }
}

/* depan + B: langsung boost. Biasa bayar 20 ring, Super gratis */
static void Mod_InstaBoost(Player *p)
{
    bool32 left = (p->moveState & MOVESTATE_FACING_LEFT) != 0;

    if (IS_MULTI_PLAYER || gSelectedCharacter != CHARACTER_SONIC || !IS_ALIVE(p) || p->isBoosting) {
        return;
    }
    if (p->moveState & (MOVESTATE_IN_AIR | MOVESTATE_GOAL_REACHED | MOVESTATE_IGNORE_INPUT | MOVESTATE_IA_OVERRIDE)) {
        return;
    }
    if (p->charState != CHARSTATE_IDLE && p->charState != CHARSTATE_WALK_A && p->charState != CHARSTATE_TURN_SLOW) {
        return;
    }
    if (!(p->frameInput & gPlayerControls.attack) || !(p->heldInput & (left ? DPAD_LEFT : DPAD_RIGHT))) {
        return;
    }
    if (!p->modOn) {
        if (gRingCount < 20) {
            return;
        }
        gRingCount -= 20;
    }

    /* B jangan ikut jadi serangan */
    p->frameInput &= ~gPlayerControls.attack;

    p->qSpeedGround = left ? -Q(9.0) : Q(9.0);
    p->isBoosting = TRUE;
    p->boostSpeed = playerBoostThresholdTable[p->boostThreshold];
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

    if (++p->modFrames >= 60) {
        p->modFrames = 0;
        if (gRingCount > 0) {
            gRingCount--;
        }
    }

    if (gRingCount == 0 || !IS_ALIVE(p) || (p->moveState & MOVESTATE_GOAL_REACHED)) {
        Mod_SuperEnd(p);
        return;
    }

    p->itemEffect |= PLAYER_ITEM_EFFECT__INVINCIBILITY;
    p->timerInvincibility = 2;

    if (p->modPose == 0) {
        Mod_Gold(p);
    }
}

/* pilih pose; 0 = pakai sprite biasa */
static s32 Mod_GetPose(Player *p)
{
    s32 cs = p->charState;

    if (!p->modOn) {
        return 0;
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
    s32 pose, frame, i, t, speed;
    u32 flip;
    OamData *oam;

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
        default: /* 5..8: atas, depan, belakang, bawah */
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

    if (s->x > -32 && s->x < DISPLAY_WIDTH + 32 && s->y > -32 && s->y < DISPLAY_HEIGHT + 32) {
        oam = OamMalloc(GET_SPRITE_OAM_ORDER(s));
        if (oam != (OamData *)iwram_end) {
            oam->all.attr0 = (s->y - 32) & 0xFF;
            oam->all.attr1 = ((s->x - 32) & 0x1FF) | flip | 0xC000;
            oam->all.attr2 = (((u32)s->graphics.dest - (u32)OBJ_VRAM0) >> 5) | (((s->frameFlags >> 12) & 3) << 10) | (s->palId << 12);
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
    "    if (p->modOn) {\n        if (!p->isBoosting) {\n            p->topSpeed = Q(8.5);\n            if (p->maxSpeed < Q(11.0)) {\n                p->maxSpeed = Q(11.0);\n            }\n        }\n        p->acceleration *= 2;\n    }\n#endif\n}")

# Super loncat lebih tinggi
sub("    rot = p->rotation - 64;\n\n    accelX = I(COS_24_8(rot * 4) * jumpHeight);",
    ON + "    if (p->modOn) {\n        jumpHeight = jumpHeight * 5 / 4;\n    }\n#endif\n\n    rot = p->rotation - 64;\n\n    accelX = I(COS_24_8(rot * 4) * jumpHeight);")

# kode mod ditaruh sebelum fungsi gambar pemain, dideklarasikan sebelum Task_PlayerMain
sub("\nvoid Task_PlayerMain(void)\n{", "\n" + ON + "static void Mod_SuperSonic(Player *p);\nstatic void Mod_InstaBoost(Player *p);\n#endif\n\nvoid Task_PlayerMain(void)\n{")
sub("    sub_8023748(p);\n\n    // from boost_effect.c",
    "    sub_8023748(p);\n" + ON + "    Mod_SuperSonic(p);\n#endif\n\n    // from boost_effect.c")
sub("    p->timerInvincibility = 0;\n    p->timerSpeedup = 0;",
    "    p->timerInvincibility = 0;\n#if (GAME == GAME_SA2)\n    p->modOn = 0;\n    p->modCount = 0;\n    p->modPose = 0;\n    p->modWasInAir = 0;\n#endif\n    p->timerSpeedup = 0;")
sub("\nvoid SA2_LABEL(sub_8024B10)(Player *p, PlayerSpriteInfo *inPsi)\n{",
    MOD + "\nvoid SA2_LABEL(sub_8024B10)(Player *p, PlayerSpriteInfo *inPsi)\n{")
sub("(gStageTime & 2) == 0))) {\n            DisplaySprite(s);",
    "(gStageTime & 2) == 0))) {\n" + ON + "            if (!Mod_DrawPose(p, s))\n#endif\n                DisplaySprite(s);")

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
    GraphicsData modGfx;
} Player;"""
open(H, "w").write(t.replace("\n} Player;", FIELDS))
open("src/game/shared/stage/mod_sprites.h", "w").write(out)
open(P, "w").write(s)
shutil.rmtree("build/gba", ignore_errors=True)
print("MOD SUPER SONIC TERPASANG")
