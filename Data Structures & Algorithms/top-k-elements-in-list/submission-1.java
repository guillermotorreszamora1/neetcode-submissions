class Solution {
    record Frequency(int count, int num) {}
    public int[] topKFrequent(int[] nums, int k) {
    Hashtable<Integer, Integer> freq = new Hashtable<>();

    for(Integer num: nums) {
        if (freq.containsKey(num)) {
            freq.put(num, freq.get(num) + 1);

        } else {
            freq.put(num, 1);
            //System.out.printf("Added %d with freq 1 to set\n",num);

        }
    }

    PriorityQueue<Frequency> maxHeap = new PriorityQueue<>(
            (a, b) -> Integer.compare(b.count(), a.count())
    );

    // Populate heap
    for (Integer key : freq.keySet()) {
        maxHeap.add(new Frequency(freq.get(key), key));
    }

    int[] answer = new int[k];
    Frequency sub_answer;

    for (int i=0; i<k;i++) {
        sub_answer = maxHeap.poll();
        if(sub_answer != null) {
            answer[i] = sub_answer.num;
        } else {
            answer [i] = 0;
        }
    }

    return answer;
}
}
