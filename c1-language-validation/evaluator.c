/* Independent-in-language, same-author finite evaluator. No cryptography. */
#include <stdio.h>
int main(void) {
    for (unsigned s=0; s<256; ++s) for (unsigned v=0; v<16; ++v) {
        int result=-1;
        if (s>0 && s<16) {
            result=0;
            for (unsigned a=0; a<2; ++a) for (unsigned b=0; b<2; ++b)
                if ((s & (1u<<(2*a+b))) && (v & (1u<<a)) && (v & (1u<<(2+b)))) result=1;
        }
        printf("%u %u %d\n",s,v,result);
    }
    return 0;
}
