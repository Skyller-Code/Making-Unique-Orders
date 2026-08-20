
def perm(le, l): #permutation (length, list)
  if le == 0:
    return [l[0:le]] #[[]]
  
  fra = l[0:le] #fraction (it gets smaller)
  orders = perm(le - 1, fra) #the lists within lists that are all in different orders
  out = [] #output
  for ele in orders: #for all of the different orders so far
    for index in range(len(fra)):
      temp = ele[0:index] + [fra[-1]] + ele[index:len(fra) - 1]
      out.append(temp)
  return out


def check(array):
  t = ()
  for i, ele in enumerate(array):
    print(f"{i + 1} : {ele}")
    t = list(t)
    t.append(tuple(ele))
    t = tuple(t)
  print(f"{len(set(t))} permutations")


def main():
  list_ = ["1", "2", "3", "4"]
  n = len(list_)
  col = perm(n, list_)
  check(col)

if __name__ == "__main__":
  main()