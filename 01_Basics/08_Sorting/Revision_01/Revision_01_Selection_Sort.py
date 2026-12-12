class Sort:
    def selection_sort(self, arr):

        n = len(arr)
        for i in range(n-1):
            min = i
            for j in range(i+1,n):
                if arr[j] < arr[min]:
                    min = j
            arr[i], arr[min] = arr[min] , arr[i]



if __name__ == "__main__":
    sol = Sort()

    array = list(map(int,input("Enter numbers to sort by selection sort (enter numbers separated  by ',': ").split(",")))
    sol.selection_sort(array)
    print(array)
