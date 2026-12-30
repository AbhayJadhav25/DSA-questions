
def minimum_container(shipments , container_limits):

    total_units = sum(shipments)
    total_capacity = sum(container_limits)

    if total_units == 0:
        return 0
    
    if total_units > total_capacity:
        return -1

    container_limits.sort(reverse = True)
    capacity = 0
    containers = 0 

    for container in container_limits : 

        capacity = container + capacity
        containers+=1

        if capacity>=total_units:
            break

    return containers

def main():
    shipments = [0,0,0]
    container_limits = [15,15,20,10]

    ans = minimum_container(shipments , container_limits)
    if ans >= 0 :
        print(f'Minimum number of containers needed: {ans}')
    else:
        print(ans)
if __name__ == "__main__":
    main()