/*
• Problem Statement: Given an array of lowercase strings strs, group all strings that are anagrams of each other together and print the number of anagram groups (plus each group).
• Input Format:
	• First line: n (number of strings)
	• Second line: n space-separated lowercase words
	
import java.util.*;

class GroupAnagrams
{
	public static int[]  freqFounder(String word)
	{
		int[] freq = new int[26];
		for(int i=0 ; i< word.length(); i++)
		{
			freq[word.charAt(i)-'a']++;
		}
		return freq;
	}
	public static void main(String[] args)
	{
		Scanner sc = new Scanner(System.in);
		int n = sc.nextInt();
		sc.nextLine();
		String s = sc.nextLine();
		String[] words = s.split(" ");
		List<List<String>> result = new ArrayList<>();
		boolean visited[] = new boolean[n]; 
		Arrays.fill(visited, false);
		
		
		
		for(int index = 0; index < n; index ++)
		{
			if(visited[index]!=true)
			{
			List<String> a = new ArrayList<>(); 
			a.add(words[index]);
			int[] freq1 = freqFounder(words[index]);
			visited[index] = true;
			
			for(int inner = index+1; inner < n; inner++)
			{
				int[] freq2 = freqFounder(words[inner]);
				
				if(Arrays.equals(freq1,freq2))
				{
					a.add(words[inner]);
					visited[inner] = true;
				}
				
				
			}
			
			result.add(a);
			
			}
		}
		
		System.out.println("Total groups: "+result.size());
		for(int i=0; i < result.size(); i++)
		{
			System.out.println(result.get(i));
		}
		
		
		
	}
}
	
*/

import java.util.*;

class GroupAnagrams {
    public static String freqKey(String word) {
        int[] freq = new int[26];
        for (int i = 0; i < word.length(); i++) {
            freq[word.charAt(i) - 'a']++;
        }
        return Arrays.toString(freq); // e.g., "[1, 0, 0, 0, 1, ...]"
    }

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        sc.nextLine();
        String[] words = sc.nextLine().trim().split("\\s+");

        Map<String, List<String>> groups = new LinkedHashMap<>();
        for (String word : words) {
            String key = freqKey(word);
            groups.computeIfAbsent(key, k -> new ArrayList<>()).add(word);
        }

        System.out.println("Total Groups: " + groups.size());
        for (List<String> group : groups.values()) {
            System.out.println(group);
        }
    }
}
