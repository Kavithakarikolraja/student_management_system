// Time Complexity: O(n)
// Space Complexity: O(min(n, charset))


/*
Problem: Given a string s, return the length of the longest substring without repeating characters.
• Example 1: s = "abcabcbb" → Output: 3 ("abc")
• Example 2: s = "bbbbb" → Output: 1 ("b")
• Example 3: s = "pwwkew" → Output: 3 ("wke")
*/
import java.util.*;


public class LengthOfLongestSubstring
{
	
	public static int  lengthOfLongestSubstring(String s)
	{
		
		if(s == null||s.length()==0)
		{
			return 0;
		}
		HashMap<Character,Integer> map = new HashMap<>();
		
		int maxLength = 0;
		int start = 0;
		int end = 0;
		
		while(end<s.length())
		{
			Character k = s.charAt(end);
			if(!map.containsKey(k))
			{
				map.put(k,end);
				end++;
			}else
			{
				int position = map.get(k);
				start = Math.max(start, position + 1);
				map.replace(k,end);
				end++;
			}
			maxLength = Math.max(maxLength,end-start);
		}
		return maxLength;
	}
	public static void main(String[] args)
	{
		Scanner sc = new Scanner(System.in);
		String s = sc.nextLine();
		System.out.println(lengthOfLongestSubstring(s));
	}
}


