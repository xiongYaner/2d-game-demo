using System.Collections;
using System.Collections.Generic;
using UnityEngine;

public class EnemyController : MonoBehaviour
{
    public float moveSpeed = 2f;
    public float moveDistance = 5f;
    private float startingX;
    private int direction = 1;

    void Start()
    {
        startingX = transform.position.x;
    }

    void Update()
    {
        // 移动
        transform.Translate(Vector2.right * direction * moveSpeed * Time.deltaTime);

        // 改变方向
        if (Mathf.Abs(transform.position.x - startingX) >= moveDistance)
        {
            direction *= -1;
            transform.localScale = new Vector3(direction, 1, 1);
        }
    }

    private void OnCollisionEnter2D(Collision2D collision)
    {
        if (collision.gameObject.tag == "Player")
        {
            GameManager.Instance.GameOver();
        }
    }
}