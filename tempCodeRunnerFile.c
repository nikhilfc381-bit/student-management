#include<math.h>
#include<stdlib.h>
int main()
{
    int id,isd,rtd,d1,m1,d2,m2,d2;
    float f;
    printf("enter the student :");
    scanf("%d",&id);
    printf("enter the issue date(day month): ");
    scanf("%d %d",&d1,&m1);
     printf("enter the return date(day month): ");
    scanf("%d %d",&d2,&m2);
    if(abs(d1-d2)<=7&& m1-m2==0){
        printf("there is no fine ... thank you for returnting it :)");
    }
    else if(abs(d1-d2)<=15&&m1-m2==0){
        f+=abs(d1-d2)*(5);
        printf("including the fine of 5₹ per day :%f",f);
        
        
    }
     else if(abs(d1-d2)<=30||m1-m2!=0){
          f+=abs(d1-d2)*(10);
        printf("including the fine of 10₹ per day :%f",f);
    
     }
     else{
         printf("sorry youre membership is cancelld due to late return ");
     }
    
    
 printf("\n---Thank you---");
 return 0;

   
}