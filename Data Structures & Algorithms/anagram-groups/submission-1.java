class Solution {
public List<List<String>> groupAnagrams(String[] strs) {
    Hashtable<String, List<String>> dictionary = new Hashtable<String, List<String>>();
    for (String string : strs) {
        String key = Arrays.stream(string.split("")).sorted().collect(Collectors.joining());
        
        if (!dictionary.containsKey(key)) {
            dictionary.put(key, new ArrayList<>());
        }
        dictionary.get(key).add(string);
        
    }
    List<List<String>> result = new ArrayList<>();

    for (String key: dictionary.keySet()) {
        result.add(dictionary.get(key));
    }
    return result;
}
}
