from flask import Blueprint, render_template, request

q4_bp = Blueprint('q4', __name__)

@q4_bp.route('/', methods=['GET', 'POST'])
def search_sort():
    # Step 1: Store Student IDs
    original_ids = [105, 102, 110, 108, 101, 115]
    
    # Step 2: Bubble Sort (Exact logic)
    bubble_sorted = original_ids.copy()
    n = len(bubble_sorted)
    for i in range(n):
        for j in range(0, n-i-1):
            if bubble_sorted[j] > bubble_sorted[j+1]:
                temp = bubble_sorted[j]
                bubble_sorted[j] = bubble_sorted[j+1]
                bubble_sorted[j+1] = temp
                
    # Step 3: Selection Sort (Exact logic)
    selection_sorted = original_ids.copy()
    n2 = len(selection_sorted)
    for i in range(n2):
        min_index = i
        for j in range(i+1, n2):
            if selection_sorted[j] < selection_sorted[min_index]:
                min_index = j
        temp = selection_sorted[i]
        selection_sorted[i] = selection_sorted[min_index]
        selection_sorted[min_index] = temp
        
    search_result = None
    if request.method == 'POST':
        try:
            target = int(request.form.get('target', 0))
            search_type = request.form.get('search_type', 'linear')
            
            found_index = -1
            if search_type == 'linear':
                # Step 4: Linear Search
                for i in range(len(original_ids)):
                    if original_ids[i] == target:
                        found_index = i
                        break
            elif search_type == 'binary':
                # Step 5: Binary Search (requires sorted array, using bubble_sorted)
                low = 0
                high = len(bubble_sorted) - 1
                while low <= high:
                    mid = (low + high) // 2
                    if bubble_sorted[mid] == target:
                        found_index = mid
                        break
                    elif bubble_sorted[mid] < target:
                        low = mid + 1
                    else:
                        high = mid - 1
            
            search_result = {
                'target': target,
                'type': search_type,
                'found_index': found_index,
                'array_used': original_ids if search_type == 'linear' else bubble_sorted
            }
        except ValueError:
            pass

    return render_template('search_sort.html', 
                           original=original_ids, 
                           bubble=bubble_sorted, 
                           selection=selection_sorted,
                           search_result=search_result)
