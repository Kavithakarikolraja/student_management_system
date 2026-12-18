/*
Problem: First Non-Repeating Character in a String
Given a lowercase string s, return the 0-based index of the first character that appears only once in the entire string. If every character repeats, return -1.
• Examples:
	• Input: s = "hexaware" → Output: 0 ('h' appears once at index 0)
	• Input: s = "aabbcc" → Output: -1
	• Input: s = "swiss" → Output: 1 ('w' appears once at index 1)
• Constraints & Rules:
	• 1 <= s.length() <= 10^5
	• Strict Rule: No nested for loops (O(n²) is banned). Aim for O(n) time and O(1) auxiliary space (using a fixed int[26] frequency array or a HashMap<Character, Integer>).

*/
import java.util.*;

public class FirstNonRepeatingCharacter
{
	public static int firstNonRepeatingcharIndex(String input)
	{
		if(input == null||input.length()==0)
		{
			return -1;
		}
		
		int[] freqArr = new int[26];
		int pos;
		for(pos=0; pos<input.length(); pos++)
		{
			freqArr[input.charAt(pos)-'a']++;
		}
		
		for(pos=0; pos<input.length(); pos++)
		{
			if(freqArr[input.charAt(pos)-'a'] == 1)
			{
				return pos;
			}
		}
	   return -1;
	}
	public static void main(String[] args)
	{
		Scanner sc = new Scanner(System.in);
		String input = sc.nextLine();
		System.out.println("The First Non-Repeating Character index is: "+firstNonRepeatingcharIndex(input));
	}

}