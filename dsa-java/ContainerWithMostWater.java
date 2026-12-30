
/*
Java DSA (Day 12): Container With Most Water

• Goal: Given an integer array height of length n, find two lines that together with the x-axis 
  form a container that holds the most water. Return the maximum area in O(N) time and O(1) space.
• Test Cases:
	• [1, 8, 6, 2, 5, 4, 8, 3, 7] → 49
	• [1, 1] → 1
*/

import java.util.*;
class ContainerWithMostWater
{
	public static int maxArea(int[] arr)
	{
		int right = arr.length-1;
		int left = 0;
		int area = 0;
		
		while(left<right)
		{
			area = Math.max(area,Math.min(arr[left],arr[right])*(right-left));
			if(arr[left]>arr[right])
			{
				right--;
			}else
			{
				left++;
			}
		}
		return area;
	}
	public static void main(String[] args)
	{
		Scanner sc = new Scanner(System.in);
		int noe = sc.nextInt();
		int[] arr = new int[noe];
		
		for(int index = 0; index < noe; index++)
		{
			arr[index] = sc.nextInt();
		}
		
		
		
		System.out.print(maxArea(arr));
	}
}