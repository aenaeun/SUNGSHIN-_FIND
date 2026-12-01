"""게시물 이미지 정리 (#20)

사진을 바꾸거나 게시물을 지우면 예전 파일이 저장소(GCS)에 계속 남아 용량만 차지하므로 같이 삭제한다.
"""

from django.db.models.signals import post_delete, pre_save
from django.dispatch import receiver

from .models import Post


@receiver(pre_save, sender=Post)
def delete_replaced_image(sender, instance, **kwargs):
    if not instance.pk:
        return
    old = Post.objects.filter(pk=instance.pk).values_list('image', flat=True).first()
    if old and old != instance.image.name:
        instance.image.storage.delete(old)


@receiver(post_delete, sender=Post)
def delete_image_with_post(sender, instance, **kwargs):
    if instance.image:
        instance.image.delete(save=False)
